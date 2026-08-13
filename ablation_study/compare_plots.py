"""
compare_plots.py  –  Gera comparações visuais entre heurística original
                     e versões melhoradas por cada variante de refinamento.

Uso:
    python compare_plots.py           # usa instâncias com maiores melhorias
    python compare_plots.py --all     # todas instâncias com melhoria > 1%
"""
from __future__ import annotations
import argparse, csv, math, sys, time
from pathlib import Path
from collections import defaultdict

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
import networkx as nx
from shapely.geometry import Polygon

_HERE          = Path(__file__).resolve().parent
_SRC_DIR       = _HERE.parent / "src"
_RESULTS_DIR   = _HERE / "results"
_OUT_DIR       = _HERE / "results" / "comparisons"
_OUT_DIR.mkdir(parents=True, exist_ok=True)

sys.path.insert(0, str(_SRC_DIR))

from geometry import segment_intersections
from graph_routing import (construir_arvore_direcionada, cortar_arvore,
                           plotar_poligonos_e_arvore)
from quadtree import (preprocess_layout_with_quadtree,
                      optimize_cluster_connections_kdtree_vertices_with_full_connectivity)
from heuristic_core import (reclassificar_tags, calcular_fo,
                             escolher_raiz_nearest, enumerar_raiz,
                             construir_grafo_mst_edge_swap,
                             compute_child_permutations,
                             cortar_arvore_com_ordem,
                             child_order_num_filhos,
                             enumerate_start_vertex)

CSV_PATH = _RESULTS_DIR / "all_results.csv"

VARIANTS_CFG = {
    "original":    {"root":"nearest",   "child":"num_filhos",  "mst":"standard", "vertex":"nearest"},
    "root_enum":   {"root":"enumerate", "child":"num_filhos",  "mst":"standard", "vertex":"nearest"},
    "child_perm":  {"root":"nearest",   "child":"permutation", "mst":"standard", "vertex":"nearest"},
    "child_2opt":  {"root":"nearest",   "child":"2opt",        "mst":"standard", "vertex":"nearest"},
    "edge_swap":   {"root":"nearest",   "child":"num_filhos",  "mst":"edge_swap","vertex":"nearest"},
    "vertex_enum": {"root":"nearest",   "child":"num_filhos",  "mst":"standard", "vertex":"enumerate"},
    "all_variants":{"root":"enumerate", "child":"permutation", "mst":"edge_swap","vertex":"enumerate"},
}

VARIANT_LABELS = {
    "original":    "Original",
    "root_enum":   "Enum. Raiz",
    "child_perm":  "Perm. Filhos",
    "child_2opt":  "2-opt Filhos",
    "edge_swap":   "Edge-swap MST",
    "vertex_enum": "Enum. Vértice",
    "all_variants":"Todos os Refinamentos",
}

# ── helpers ──────────────────────────────────────────────────────────────────
def do_preprocess(layout):
    result = list(layout)
    for p in list(result):
        for interior in p.interiors:
            result.append(Polygon(interior))
    seen = set()
    for i, f1 in enumerate(result):
        for j, f2 in enumerate(result):
            if i != j and f1.intersects(f2):
                seen.add(tuple(sorted((i, j))))
    for i, j in list(seen):
        try:
            part = segment_intersections(result[i], result[j])
            result[i], result[j] = [Polygon(k) for k in part]
        except Exception:
            pass
    if not result:
        return []
    return preprocess_layout_with_quadtree(result)


def run_variant(positions, vcfg, tl=30.0, G_std=None, G_es_cache=None):
    if G_es_cache is None:
        G_es_cache = {}
    t0 = time.time()
    meta = {}
    def tl_rem(): return max(0.2, tl - (time.time() - t0))

    if vcfg["mst"] == "edge_swap":
        if "G" in G_es_cache:
            G = G_es_cache["G"]
            meta.update(G_es_cache.get("meta", {}))
        else:
            G, es_meta = construir_grafo_mst_edge_swap(
                positions, lambda m, p: escolher_raiz_nearest(m, p), tl_rem())
            meta.update(es_meta)
            G_es_cache["G"] = G
            G_es_cache["meta"] = es_meta
    else:
        if G_std is None:
            G_std = optimize_cluster_connections_kdtree_vertices_with_full_connectivity(
                positions, plot=False)
        G = G_std

    fo_total = 0.0
    last_arvore = last_raiz = last_caminho = None
    for comp in nx.connected_components(G):
        sub = G.subgraph(comp)
        if vcfg["root"] == "enumerate":
            raiz, _, _ = enumerar_raiz(sub, positions, tl_rem())
        else:
            raiz = escolher_raiz_nearest(sub, positions)
        arvore = construir_arvore_direcionada(sub, raiz)

        child_cache = None
        if vcfg["child"] in ("permutation", "2opt"):
            child_cache = compute_child_permutations(
                arvore, raiz, mode=vcfg["child"], time_limit=tl_rem())
        if child_cache:
            cof = lambda G2, r, c=child_cache: c.get(r, child_order_num_filhos(G2, r))
        else:
            cof = child_order_num_filhos

        if vcfg["child"] in ("permutation", "2opt"):
            raw = cortar_arvore_com_ordem(arvore, raiz, cof)
        else:
            raw = cortar_arvore(arvore, raiz)

        if vcfg["vertex"] == "enumerate":
            fo_ve, best_cam_ve, _ = enumerate_start_vertex(arvore, raiz, cof, tl_rem())
            caminho = best_cam_ve if best_cam_ve is not None else reclassificar_tags(raw)
            fo_comp = fo_ve
        else:
            caminho = reclassificar_tags(raw)
            fo_comp = calcular_fo(caminho)

        fo_total += fo_comp
        last_arvore, last_raiz, last_caminho = arvore, raiz, caminho

    return fo_total, last_arvore, last_raiz, last_caminho or []


# ── Plot de comparação ────────────────────────────────────────────────────────
def draw_single(ax_path, ax_tree, arvore, caminho, raiz, fo, label, color):
    """Desenha caminho + árvore em dois axes."""
    for ax in (ax_path, ax_tree):
        ax.set_facecolor("#F8F8F8")
        ax.set_aspect("equal")

    if arvore is None or raiz is None or not caminho:
        ax_path.text(0.5, 0.5, "sem resultado", ha="center", va="center",
                     transform=ax_path.transAxes, color="gray")
        ax_tree.text(0.5, 0.5, "sem resultado", ha="center", va="center",
                     transform=ax_tree.transAxes, color="gray")
        return

    # ── Caminho (layout real) ─────────────────────────────────────────────────
    plt.sca(ax_path)
    # polígonos
    for node in arvore.nodes():
        poly = arvore.nodes[node].get("poligono")
        if poly is None:
            continue
        xs, ys = poly.exterior.xy
        ax_path.fill(xs, ys, alpha=0.25, color=color)
        ax_path.plot(xs, ys, color=color, linewidth=0.8)

    # segmentos do caminho coloridos por tag
    CUT_COLOR = "#E53935"
    AIR_COLOR = "#90A4AE"
    for seg, tag in caminho:
        try:
            c0, c1 = seg.coords[0], seg.coords[1]
            col = CUT_COLOR if tag == "cut" else AIR_COLOR
            lw  = 1.8 if tag == "cut" else 0.9
            ax_path.plot([c0[0], c1[0]], [c0[1], c1[1]], color=col,
                         linewidth=lw, zorder=3)
        except Exception:
            pass

    # marcador de início
    try:
        first_seg = caminho[0][0]
        sx, sy = first_seg.coords[0]
        ax_path.plot(sx, sy, "g^", markersize=7, zorder=5, label="início")
    except Exception:
        pass

    # legenda simplificada
    from matplotlib.lines import Line2D
    handles = [
        Line2D([0], [0], color=CUT_COLOR, lw=2, label="corte"),
        Line2D([0], [0], color=AIR_COLOR, lw=1.5, linestyle="--", label="ar"),
        Line2D([0], [0], marker="^", color="g", lw=0, markersize=6, label="início"),
    ]
    ax_path.legend(handles=handles, fontsize=7, loc="upper right")
    ax_path.set_title(f"{label}\nFO = {fo:.3f}", fontsize=9, fontweight="bold",
                      color="#333333")
    ax_path.set_xticks([]); ax_path.set_yticks([])

    # ── Árvore hierárquica ────────────────────────────────────────────────────
    plt.sca(ax_tree)
    try:
        plotar_poligonos_e_arvore(arvore, caminho=caminho, raiz=raiz,
                                  hierarquia=True, indices=False)
        # pega a figura atual e copia o conteúdo para ax_tree
        fig_tmp = plt.gcf()
        if fig_tmp is not plt.gcf():
            pass
    except Exception:
        pass

    ax_tree.set_title(f"Árvore — {label}", fontsize=8, color="#333333")
    ax_tree.set_xticks([]); ax_tree.set_yticks([])


def make_comparison_figure(iname, variants_results, fo_csv):
    """
    variants_results: lista de (vname, fo, arvore, raiz, caminho)
    fo_csv: dict vname -> fo do CSV (para validação)
    """
    n_vars = len(variants_results)
    # 2 linhas (caminho + árvore) × n_vars colunas
    fig = plt.figure(figsize=(6 * n_vars, 10))
    fig.suptitle(f"Comparação de resultados — {iname}",
                 fontsize=12, fontweight="bold", y=0.98)

    colors = ["#2196F3", "#4CAF50", "#FF9800", "#9C27B0", "#F44336",
              "#00BCD4", "#795548"]

    gs = gridspec.GridSpec(2, n_vars, hspace=0.35, wspace=0.15,
                           top=0.93, bottom=0.03)

    for col, (vname, fo, arvore, raiz, caminho) in enumerate(variants_results):
        ax_path = fig.add_subplot(gs[0, col])
        ax_tree = fig.add_subplot(gs[1, col])

        color = colors[col % len(colors)]
        label = VARIANT_LABELS.get(vname, vname)

        # Valida: FO recalculado vs CSV
        fo_csv_val = fo_csv.get(vname)
        match = ""
        if fo_csv_val is not None and not math.isnan(fo_csv_val):
            diff = abs(fo - fo_csv_val) / (abs(fo_csv_val) + 1e-12)
            match = f"  ✓ CSV={fo_csv_val:.3f}" if diff < 0.005 else f"  ⚠ CSV={fo_csv_val:.3f}"

        # Desenha caminho nos polígonos
        _draw_path_on_ax(ax_path, arvore, caminho, raiz, color,
                         title=f"{label}{match}\nFO={fo:.4f}")
        # Desenha árvore
        _draw_tree_on_ax(ax_tree, arvore, raiz, caminho, color,
                         title=f"Árvore MST — {label}")

    return fig


def _draw_path_on_ax(ax, arvore, caminho, raiz, color, title=""):
    ax.set_aspect("equal")
    ax.set_facecolor("#F5F5F5")
    ax.set_title(title, fontsize=8, pad=3)
    ax.set_xticks([]); ax.set_yticks([])

    if arvore is None or not caminho:
        ax.text(0.5, 0.5, "sem resultado", ha="center", va="center",
                transform=ax.transAxes, color="gray", fontsize=8)
        return

    for node in arvore.nodes():
        poly = arvore.nodes[node].get("poligono")
        if poly is None:
            continue
        xs, ys = poly.exterior.xy
        ax.fill(xs, ys, alpha=0.20, color=color)
        ax.plot(xs, ys, color=color, linewidth=0.7)

    CUT_C = "#E53935"; AIR_C = "#90CAF9"
    cut_segs, air_segs = [], []
    for seg, tag in caminho:
        try:
            c0, c1 = seg.coords[0], seg.coords[1]
            if tag == "cut":
                cut_segs.append(([c0[0], c1[0]], [c0[1], c1[1]]))
            else:
                air_segs.append(([c0[0], c1[0]], [c0[1], c1[1]]))
        except Exception:
            pass

    for xs, ys in air_segs:
        ax.plot(xs, ys, color=AIR_C, linewidth=0.8, alpha=0.7, zorder=2)
    for xs, ys in cut_segs:
        ax.plot(xs, ys, color=CUT_C, linewidth=1.5, zorder=3)

    try:
        sx, sy = caminho[0][0].coords[0]
        ax.plot(sx, sy, "g^", markersize=8, zorder=5)
    except Exception:
        pass

    from matplotlib.lines import Line2D
    ax.legend(handles=[
        Line2D([0], [0], color=CUT_C, lw=2, label="corte"),
        Line2D([0], [0], color=AIR_C, lw=1.5, label="ar"),
        Line2D([0], [0], marker="^", color="g", lw=0, markersize=6, label="início"),
    ], fontsize=6, loc="upper right", framealpha=0.7)


def _draw_tree_on_ax(ax, arvore, raiz, caminho, color, title=""):
    ax.set_aspect("equal")
    ax.set_facecolor("#F5F5F5")
    ax.set_title(title, fontsize=8, pad=3)
    ax.set_xticks([]); ax.set_yticks([])

    if arvore is None:
        ax.text(0.5, 0.5, "sem resultado", ha="center", va="center",
                transform=ax.transAxes, color="gray", fontsize=8)
        return

    # Desenha polígonos com índice
    centroids = {}
    for node in arvore.nodes():
        poly = arvore.nodes[node].get("poligono")
        if poly is None:
            continue
        xs, ys = poly.exterior.xy
        ax.fill(xs, ys, alpha=0.15, color=color)
        ax.plot(xs, ys, color=color, linewidth=0.7)
        cx, cy = poly.centroid.x, poly.centroid.y
        centroids[node] = (cx, cy)
        is_root = (node == raiz)
        ax.text(cx, cy, str(node),
                ha="center", va="center", fontsize=6,
                fontweight="bold" if is_root else "normal",
                color="#B71C1C" if is_root else "#333",
                zorder=5)

    # Arestas da árvore
    for u, v in arvore.edges():
        if u in centroids and v in centroids:
            cx1, cy1 = centroids[u]
            cx2, cy2 = centroids[v]
            ax.annotate("", xy=(cx2, cy2), xytext=(cx1, cy1),
                        arrowprops=dict(arrowstyle="-|>", color="#555",
                                        lw=1.0, mutation_scale=8),
                        zorder=4)

    # Raiz marcada
    if raiz in centroids:
        rx, ry = centroids[raiz]
        ax.plot(rx, ry, "r*", markersize=12, zorder=6)

    from matplotlib.lines import Line2D
    ax.legend(handles=[
        Line2D([0], [0], marker="*", color="r", lw=0, markersize=8, label="raiz"),
    ], fontsize=6, loc="upper right", framealpha=0.7)


# ── Main ──────────────────────────────────────────────────────────────────────
def load_improvements(min_delta=-100.0, max_results=6):
    """Carrega instâncias com melhoria significativa do CSV."""
    rows = list(csv.DictReader(open(CSV_PATH)))
    pivot = defaultdict(dict)
    for r in rows:
        try:
            fo = float(r["fo"])
            if math.isnan(fo): continue
            if int(r["timeout"]) == 1 and fo < 1e-9: continue
            pivot[r["instance"]][r["variant"]] = fo
        except Exception:
            pass

    # Para cada instância, encontra o melhor refinamento
    best_per_inst = {}
    for iname, vd in pivot.items():
        if "original" not in vd:
            continue
        fo_orig = vd["original"]
        best_delta = 0.0
        best_vname = None
        best_fo = fo_orig
        for vname, fo in vd.items():
            if vname == "original":
                continue
            delta = (fo - fo_orig) / fo_orig * 100
            if delta < best_delta:
                best_delta = delta
                best_vname = vname
                best_fo = fo
        if best_vname and best_delta < min_delta:
            best_per_inst[iname] = (best_delta, best_vname, fo_orig, best_fo, vd)

    # Ordena por melhoria e pega os melhores
    ranked = sorted(best_per_inst.items(), key=lambda x: x[1][0])
    return ranked[:max_results]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--all", action="store_true",
                        help="Processa todas instâncias com melhoria > 1%")
    parser.add_argument("--min-delta", type=float, default=-2.0,
                        help="Delta mínimo (%). Padrão: -2.0 (2%% de melhoria)")
    parser.add_argument("--n", type=int, default=8,
                        help="Número máximo de instâncias. Padrão: 8")
    args = parser.parse_args()

    min_delta = -0.1 if args.all else args.min_delta
    candidates = load_improvements(min_delta=min_delta, max_results=args.n)

    if not candidates:
        print("Nenhuma instância com melhoria encontrada no CSV.")
        return

    print(f"Gerando comparações para {len(candidates)} instâncias...\n")

    from data.load_instances import load_all_instances
    instances = dict(load_all_instances())

    generated = []
    for iname, (best_delta, best_vname, fo_orig_csv, best_fo_csv, vd_csv) in candidates:
        if iname not in instances:
            print(f"  SKIP {iname}: arquivo de instância não encontrado")
            continue

        print(f"  [{iname}]  melhor: {best_vname} ({best_delta:+.2f}%)")

        ipolys = instances[iname]
        try:
            positions = do_preprocess(list(ipolys))
            if not positions:
                print(f"    SKIP: preprocessing vazio")
                continue
            G_std = optimize_cluster_connections_kdtree_vertices_with_full_connectivity(
                positions, plot=False)
        except Exception as e:
            print(f"    SKIP: preproc erro — {e}")
            continue

        # Variantes a comparar: original + best + outros que também melhoraram
        to_compare = ["original", best_vname]
        for vname, fo in vd_csv.items():
            if vname not in ("original", best_vname):
                delta = (fo - fo_orig_csv) / fo_orig_csv * 100
                if delta < -0.5 and vname not in to_compare:
                    to_compare.append(vname)
        to_compare = to_compare[:4]  # máx 4 colunas

        results = []
        G_es_cache = {}
        for vname in to_compare:
            vcfg = VARIANTS_CFG[vname]
            try:
                tl = 60.0 if vcfg["mst"] == "edge_swap" else 30.0
                fo, arvore, raiz, caminho = run_variant(
                    positions, vcfg, tl=tl,
                    G_std=G_std,
                    G_es_cache=G_es_cache if vcfg["mst"] == "edge_swap" else None)
                print(f"    {vname:<15}  FO={fo:.4f}  (CSV={vd_csv.get(vname,'?')})")
            except Exception as e:
                print(f"    {vname:<15}  ERRO: {e}")
                fo, arvore, raiz, caminho = float("nan"), None, None, []
            results.append((vname, fo, arvore, raiz, caminho))

        # Gera figura
        fig = make_comparison_figure(iname, results, vd_csv)
        safe = iname.replace("/", "__").replace("\\", "__").split(".")[0]
        out_png = _OUT_DIR / f"cmp_{safe}.png"
        fig.savefig(str(out_png), dpi=100, bbox_inches="tight",
                    facecolor="white")
        plt.close(fig)
        print(f"    → salvo: {out_png.name}\n")
        generated.append(out_png)

    print(f"\nGerados {len(generated)} arquivos em:")
    print(f"  {_OUT_DIR}")
    return generated


if __name__ == "__main__":
    main()
