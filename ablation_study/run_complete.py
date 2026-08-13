"""
run_complete.py
===============
Script principal de experimentos — versão corrigida.

Uso:
    python3 run_complete.py [--budget SEG] [--tl SEG] [--reset-all]

Parâmetros:
    --budget   SEG      Tempo total de execução por invocação (padrão 300 s)
    --tl       SEG      Tempo limite fixo por variante/instância (padrão 30 s)
    --reset-all         Apaga todos os resultados e recomeça do zero

O script retoma de onde parou (resultados já no CSV são pulados).
Ao final da execução, atualiza automaticamente o relatório Excel + gráficos.

Correções aplicadas vs. versões anteriores:
  - _build_full_graph: grafo completo O(N²) em vez de esparso (~N arestas)
  - enumerate_start_vertex: retorna (fo, caminho, n_evals) — caminho correto
  - reclassificar_tags: usa set de segmentos já cortados em vez de
    linha_esta_na_lista — impede que segmentos de abordagem (0,0)→polígono
    sejam confundidos com arestas de polígono e marcados erroneamente como 'd'
  - enumerate_start_vertex: abordagem e retorno explícitos por vértice candidato,
    sem interferir com reclassificar_tags
"""
from __future__ import annotations

import argparse
import csv
import math
import py_compile
import sys
import threading
import time
from datetime import datetime
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import networkx as nx
from shapely.geometry import MultiPolygon, Polygon

_HERE          = Path(__file__).resolve().parent
_SRC_DIR       = _HERE.parent / "src"
_RESULTS_DIR   = _HERE / "results"

# Força recompilação do heuristic_core para garantir que o cache .pyc
# nunca oculte correções aplicadas ao fonte.
try:
    py_compile.compile(str(_SRC_DIR / "heuristic_core.py"), doraise=True)
except Exception:
    pass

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

# ---------------------------------------------------------------------------
# Variantes
# ---------------------------------------------------------------------------
VARIANTS = {
    "original":    {"root": "nearest",  "child": "num_filhos",  "mst": "standard", "vertex": "nearest"},
    "root_enum":   {"root": "enumerate","child": "num_filhos",  "mst": "standard", "vertex": "nearest"},
    "child_perm":  {"root": "nearest",  "child": "permutation", "mst": "standard", "vertex": "nearest"},
    "child_2opt":  {"root": "nearest",  "child": "2opt",        "mst": "standard", "vertex": "nearest"},
    "edge_swap":   {"root": "nearest",  "child": "num_filhos",  "mst": "edge_swap","vertex": "nearest"},
    "vertex_enum": {"root": "nearest",  "child": "num_filhos",  "mst": "standard", "vertex": "enumerate"},
    "all_variants":{"root": "enumerate","child": "permutation", "mst": "edge_swap","vertex": "enumerate"},
}
VNAMES = list(VARIANTS.keys())

CSV_PATH = _RESULTS_DIR / "all_results.csv"
FIELDS   = ["variant","instance","n_polygons","fo","time_s","timeout",
             "root_enum_candidates","edge_swap_improvements","edge_swap_evals",
             "vertex_enum_evals","timestamp"]

# ---------------------------------------------------------------------------
# Timeout cross-platform via thread daemon
# ---------------------------------------------------------------------------
class _TO(Exception): pass

def run_with_timeout(fn, args, timeout):
    """
    Executa fn(*args) em uma thread daemon.
    Se não terminar em `timeout` segundos, levanta _TO().
    A thread continua em background mas não bloqueia o loop principal.
    Compatível com Windows (sem SIGALRM).
    """
    result  = [None]
    exc     = [None]

    def _target():
        try:
            result[0] = fn(*args)
        except Exception as e:
            exc[0] = e

    t = threading.Thread(target=_target, daemon=True)
    t.start()
    t.join(timeout)
    if t.is_alive():
        raise _TO()
    if exc[0] is not None:
        raise exc[0]
    return result[0]

# ---------------------------------------------------------------------------
# CSV helpers
# ---------------------------------------------------------------------------
def setup_dirs():
    for v in VARIANTS:
        for s in ("paths", "plots", "plots_tree"):
            (_RESULTS_DIR / v / s).mkdir(parents=True, exist_ok=True)

def load_done():
    done = set()
    if CSV_PATH.exists():
        with open(CSV_PATH, "r", newline="", encoding="utf-8") as f:
            for row in csv.DictReader(f):
                done.add((row["variant"], row["instance"]))
    return done

def remove_variants_from_csv(variants_to_remove: list[str]):
    """Remove linhas de variantes específicas do CSV (resultados bugados)."""
    if not CSV_PATH.exists():
        return 0
    rows = []
    with open(CSV_PATH, "r", newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    kept = [r for r in rows if r["variant"] not in variants_to_remove]
    removed = len(rows) - len(kept)
    with open(CSV_PATH, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(kept)
    return removed

def remove_edge_swap_timeouts():
    """Remove linhas de edge_swap/all_variants com FO=0 e timeout=1 (TL muito curto)."""
    if not CSV_PATH.exists():
        return 0
    with open(CSV_PATH, "r", newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    def _is_bad(r):
        if r["variant"] not in ("edge_swap", "all_variants"):
            return False
        try:
            return int(r["timeout"]) == 1 and abs(float(r["fo"])) < 1e-9
        except Exception:
            return False
    kept   = [r for r in rows if not _is_bad(r)]
    removed = len(rows) - len(kept)
    with open(CSV_PATH, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(kept)
    return removed

def write_row(writer, csv_f, vname, iname, n_poly, fo, ts, to, meta):
    row = {
        "variant":   vname, "instance": iname, "n_polygons": n_poly,
        "fo":        f"{fo:.6f}" if not math.isnan(fo) else "nan",
        "time_s":    f"{ts:.4f}", "timeout": int(to),
        "root_enum_candidates":   meta.get("root_enum_candidates", 0),
        "edge_swap_improvements": meta.get("edge_swap_improvements", 0),
        "edge_swap_evals":        meta.get("edge_swap_evals", 0),
        "vertex_enum_evals":      meta.get("vertex_enum_evals", 0),
        "timestamp": datetime.now().isoformat(),
    }
    writer.writerow(row)
    csv_f.flush()

def read_original(iname):
    if not CSV_PATH.exists():
        return None, None
    with open(CSV_PATH, "r", newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            if row["variant"] == "original" and row["instance"] == iname:
                try:
                    return float(row["fo"]), float(row["time_s"])
                except Exception:
                    return None, None
    return None, None

# ---------------------------------------------------------------------------
# Preprocessing
# ---------------------------------------------------------------------------
def flatten_polys(layout):
    out = []
    for p in layout:
        if isinstance(p, MultiPolygon):
            out.extend(list(p.geoms))
        elif hasattr(p, "exterior"):
            out.append(p)
    return out

def do_preprocess(layout):
    result = flatten_polys(layout)
    for p in list(result):
        if hasattr(p, "interiors"):
            for interior in p.interiors:
                result.append(Polygon(interior))
    result = flatten_polys(result)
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
    result = flatten_polys(result)
    if not result:
        return []
    return preprocess_layout_with_quadtree(result)

# ---------------------------------------------------------------------------
# Variant runner
# ---------------------------------------------------------------------------
def run_variant(positions, vcfg, tl, G_std, G_es_cache):
    t0 = time.time()
    timeout = False
    meta = {}

    def tl_rem():
        return max(0.2, tl - (time.time() - t0))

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
        G = G_std

    fo_total = 0.0
    last_arvore = last_raiz = last_caminho = None
    re_total = 0

    for comp in nx.connected_components(G):
        if time.time() - t0 > tl:
            timeout = True
            break
        sub = G.subgraph(comp)

        if vcfg["root"] == "enumerate":
            raiz, _, n_r = enumerar_raiz(sub, positions, tl_rem())
            re_total += n_r
        else:
            raiz = escolher_raiz_nearest(sub, positions)

        arvore = construir_arvore_direcionada(sub, raiz)

        child_cache = None
        if vcfg["child"] in ("permutation", "2opt"):
            child_cache = compute_child_permutations(
                arvore, raiz, mode=vcfg["child"], time_limit=tl_rem())

        if child_cache is not None:
            def cof(G2, r, _c=child_cache):
                return _c.get(r, child_order_num_filhos(G2, r))
        else:
            cof = child_order_num_filhos

        if vcfg["child"] in ("permutation", "2opt"):
            raw = cortar_arvore_com_ordem(arvore, raiz, cof)
        else:
            raw = cortar_arvore(arvore, raiz)

        if vcfg["vertex"] == "enumerate":
            fo_ve, best_cam_ve, n_ve = enumerate_start_vertex(
                arvore, raiz, cof, tl_rem())
            caminho = best_cam_ve if best_cam_ve is not None else reclassificar_tags(raw)
            fo_comp = fo_ve
            meta["vertex_enum_evals"] = meta.get("vertex_enum_evals", 0) + n_ve
        else:
            caminho = reclassificar_tags(raw)
            fo_comp = calcular_fo(caminho)

        fo_total += fo_comp
        last_arvore, last_raiz, last_caminho = arvore, raiz, caminho

    meta["root_enum_candidates"] = re_total
    return {
        "fo": fo_total, "time_s": time.time() - t0, "timeout": timeout,
        "meta": meta, "arvore": last_arvore, "raiz": last_raiz,
        "caminho": last_caminho or [],
    }

# ---------------------------------------------------------------------------
# Plot / path helpers
# ---------------------------------------------------------------------------
def save_plot(vname, iname, arvore, caminho, raiz, tree=False):
    if arvore is None or raiz is None or not caminho:
        return
    try:
        safe   = iname.replace("/", "__").replace("\\", "__").split(".")[0]
        subdir = "plots_tree" if tree else "plots"
        plotar_poligonos_e_arvore(arvore, caminho=caminho, raiz=raiz,
                                  hierarquia=tree, indices=(not tree))
        plt.savefig(str(_RESULTS_DIR / vname / subdir / f"{safe}.png"),
                    dpi=72, bbox_inches="tight")
        plt.close()
    except Exception:
        plt.close("all")

def save_path(vname, iname, fo, time_s, caminho):
    safe = iname.replace("/", "__").replace("\\", "__")
    fp = _RESULTS_DIR / vname / "paths" / f"{safe}.txt"
    with open(fp, "w", encoding="utf-8") as fh:
        fh.write(f"Instancia: {iname}\nVariante: {vname}\n"
                 f"FO: {fo:.6f}\nTempo: {time_s:.4f}s\n\n")
        for seg, tag in caminho:
            try:
                c0, c1 = seg.coords[0], seg.coords[1]
                fh.write(f"{c0[0]} {c0[1]} {c1[0]} {c1[1]} {tag}\n")
            except Exception:
                pass

# ---------------------------------------------------------------------------
# Main loop
# ---------------------------------------------------------------------------
def main():
    parser = argparse.ArgumentParser(description="Experimentos heurística corte laser")
    parser.add_argument("--budget",    type=float, default=300.0,
                        help="Tempo total de execução (s). Padrão: 300")
    parser.add_argument("--tl",        type=float, default=30.0,
                        help="Tempo limite por variante/instância (s). Padrão: 30")
    parser.add_argument("--reset-buggy", action="store_true",
                        help="Remove resultados antigos de edge_swap e all_variants (bugados)")
    parser.add_argument("--reset-edge-timeouts", action="store_true",
                        help="Remove linhas de edge_swap/all_variants com FO=0 e timeout=1 "
                             "(rodadas com TL mínimo muito curto)")
    parser.add_argument("--reset-all", action="store_true",
                        help="Apaga todos os resultados e recomeça do zero")
    args = parser.parse_args()

    budget   = args.budget
    tl       = args.tl          # TL fixo para todos os métodos
    tl_prep  = tl + 3.0         # preprocessing tem margem extra

    setup_dirs()

    # Apaga tudo e recomeça do zero
    if args.reset_all:
        if CSV_PATH.exists():
            CSV_PATH.unlink()
        import shutil
        for vname in VARIANTS:
            for subdir in ("paths", "plots", "plots_tree"):
                d = _RESULTS_DIR / vname / subdir
                if d.exists():
                    shutil.rmtree(d)
                    d.mkdir(parents=True, exist_ok=True)
        print("[reset-all] CSV e plots apagados. Recomeçando do zero.")

    # Reseta variantes com bug corrigido, se pedido
    if args.reset_buggy:
        n_removed = remove_variants_from_csv(["edge_swap", "all_variants"])
        print(f"[reset] {n_removed} linhas removidas (edge_swap + all_variants bugados).")

    # Remove apenas edge_swap timeouts com FO=0 (TL mínimo muito curto)
    if args.reset_edge_timeouts:
        n_removed = remove_edge_swap_timeouts()
        print(f"[reset] {n_removed} linhas edge_swap/all_variants com FO=0+timeout removidas.")

    from data.load_instances import load_all_instances
    instances = load_all_instances()
    instances.sort(key=lambda x: len(x[1]))  # menores primeiro

    done    = load_done()
    n_total = len(VARIANTS) * len(instances)
    n_done0 = len(done)

    pending = [(n, p) for n, p in instances
               if any((v, n) not in done for v in VNAMES)]

    print("=" * 65)
    print("  Experimentos — Heurística de Corte Laser")
    print("=" * 65)
    print(f"  Instâncias: {len(instances)} | Variantes: {len(VARIANTS)}")
    print(f"  Total var×inst: {n_total} | Prontos: {n_done0} | Pendentes: {len(pending)}")
    print(f"  Budget: {budget:.0f}s | TL por variante: {tl}s (fixo)")
    print("=" * 65)

    if not pending:
        print("  Tudo pronto! Gerando análise...")
        _run_analysis()
        return

    csv_new = not CSV_PATH.exists() or n_done0 == 0
    t_global = time.time()
    rc = 0

    with open(CSV_PATH, "a", newline="", encoding="utf-8") as csv_f:
        writer = csv.DictWriter(csv_f, fieldnames=FIELDS)
        if csv_new:
            writer.writeheader()

        for iname, ipolys in pending:
            if time.time() - t_global >= budget:
                break

            # ── Preprocessing compartilhado ──────────────────────────────
            try:
                def _prep():
                    pos = do_preprocess(list(ipolys))
                    if not pos:
                        return None, None
                    G = optimize_cluster_connections_kdtree_vertices_with_full_connectivity(
                        pos, plot=False)
                    return pos, G

                prep_result = run_with_timeout(_prep, [], tl_prep)
                if prep_result is None or prep_result[0] is None:
                    continue
                positions, G_std = prep_result
            except _TO:
                for vname in VNAMES:
                    if (vname, iname) not in done:
                        write_row(writer, csv_f, vname, iname, len(ipolys),
                                  float("nan"), tl_prep, True, {})
                        done.add((vname, iname))
                        rc += 1
                print(f"  PREP-TIMEOUT {iname} ({len(ipolys)}p)")
                continue
            except Exception as e:
                print(f"  PREP-ERR {iname}: {e}")
                continue

            # ── Heurística original ───────────────────────────────────────
            fo_orig_v = None

            if ("original", iname) not in done:
                try:
                    res = run_with_timeout(
                        run_variant,
                        [positions, VARIANTS["original"], tl, G_std, {}],
                        tl + 6)
                    fo_o, ts_o, to_o = res["fo"], res["time_s"], res["timeout"]
                    arv_o, rai_o, cam_o, meta_o = (res["arvore"], res["raiz"],
                                                    res["caminho"], res["meta"])
                    fo_orig_v = fo_o
                except Exception:
                    fo_o, ts_o, to_o = float("nan"), tl, True
                    arv_o, rai_o, cam_o, meta_o = None, None, [], {}

                write_row(writer, csv_f, "original", iname,
                          len(positions), fo_o, ts_o, to_o, meta_o)
                save_plot("original", iname, arv_o, cam_o, rai_o)
                save_path("original", iname, fo_o, ts_o, cam_o)
                done.add(("original", iname))
                rc += 1
                _print_progress(n_done0 + rc, n_total, "original", iname,
                                fo_o, ts_o, to_o, tl, False,
                                t_global, rc)
            else:
                fo_orig_v, _ = read_original(iname)

            if fo_orig_v is None:
                fo_orig_v, _ = read_original(iname)

            if time.time() - t_global >= budget:
                break

            for vname, vcfg in VARIANTS.items():
                if vname == "original" or (vname, iname) in done:
                    continue
                if time.time() - t_global >= budget:
                    break

                tl_this = tl  # TL fixo igual para todos os métodos

                # Cache isolado: cada variante recebe um dict vazio próprio.
                # Garante comparação justa — nenhuma variante herda o grafo
                # de edge_swap calculado em background por uma thread anterior.
                variant_es_cache = {}

                t0 = time.time()
                err = None
                try:
                    res = run_with_timeout(
                        run_variant,
                        [positions, vcfg, tl_this, G_std, variant_es_cache],
                        tl_this + 6)
                    fo, ts, to, meta = (res["fo"], res["time_s"],
                                         res["timeout"], res["meta"])
                    arv, rai, cam = res["arvore"], res["raiz"], res["caminho"]
                except _TO:
                    fo, ts, to = float("nan"), tl_this, True
                    arv, rai, cam, meta = None, None, [], {}
                    err = "thread-TO"
                except Exception as e:
                    fo, ts, to = float("nan"), time.time() - t0, False
                    arv, rai, cam, meta = None, None, [], {}
                    err = str(e)[:50]

                improved = (fo_orig_v is not None
                            and not math.isnan(fo)
                            and not (to and fo < 1e-9)   # descarta FO=0 por timeout
                            and fo < fo_orig_v - 1e-6)

                write_row(writer, csv_f, vname, iname,
                          len(positions), fo, ts, to, meta)
                save_plot(vname, iname, arv, cam, rai)
                save_path(vname, iname, fo, ts, cam)

                if improved:
                    save_plot(vname, iname, arv, cam, rai, tree=True)
                    # Também salva tree do original para comparação
                    tf = (_RESULTS_DIR / "original" / "plots_tree" /
                          f"{iname.replace('/','__').replace(chr(92),'__').split('.')[0]}.png")
                    if not tf.exists():
                        try:
                            ro = run_variant(positions, VARIANTS["original"],
                                             tl, G_std, {})
                            save_plot("original", iname, ro["arvore"],
                                      ro["caminho"], ro["raiz"], tree=True)
                        except Exception:
                            pass

                done.add((vname, iname))
                rc += 1
                _print_progress(n_done0 + rc, n_total, vname, iname,
                                fo, ts, to, tl_this, improved,
                                t_global, rc, err)

    total_done = len(load_done())
    elapsed = time.time() - t_global
    pct = 100 * total_done / n_total
    print()
    print("=" * 65)
    print(f"  +{rc} nesta execução | Total: {total_done}/{n_total} ({pct:.1f}%)")
    print(f"  Tempo decorrido: {elapsed:.1f}s")
    print("=" * 65)

    # Gera análise sempre ao final
    print("\n  Gerando análise e relatório Excel...")
    _run_analysis()


def _print_progress(n_now, n_total, vname, iname, fo, ts, to, tl, improved,
                    t_global, rc, err=None):
    pct = 100 * n_now / n_total
    rem = n_total - n_now
    eta = (time.time() - t_global) / rc * rem if rc else 0
    flags = ("[TO]" if to else "    ") + (" *" if improved else "  ")
    er_s  = f" E={err[:20]}" if err else ""
    print(f"[{n_now:>4}/{n_total}]{pct:>5.1f}% {vname:<14} "
          f"{iname[:30]:<30} FO={fo:>10.2f} {flags} "
          f"t={ts:>5.2f}s[{tl:.1f}s] "
          f"ETA:{int(eta//60)}m{int(eta%60)}s{er_s}")


def _run_analysis():
    """Chama o script de análise para gerar gráficos e Excel."""
    analysis_py = _HERE / "analysis" / "analyze.py"
    if not analysis_py.exists():
        print(f"  [aviso] {analysis_py} não encontrado, pulando análise.")
        return
    import subprocess
    result = subprocess.run(
        [sys.executable, str(analysis_py)],
        capture_output=True, text=True
    )
    # Repassa stdout/stderr
    if result.stdout:
        for line in result.stdout.splitlines():
            print(f"  {line}")
    if result.returncode != 0 and result.stderr:
        print(f"  [erro análise] {result.stderr[:300]}")


if __name__ == "__main__":
    main()
