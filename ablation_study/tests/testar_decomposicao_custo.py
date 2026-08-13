"""
testar_decomposicao_custo.py
==============================
Decompõe o "custo da correção de precedência" em dois efeitos independentes:
  A) original        -- traversal interleaved/oportunista, SEM garantia de Π
  B) sequencial       -- passeio sequencial (DFS pré-ordem), SEM garantia de Π
  C) sequencial+Π     -- passeio sequencial COM garantia de Π (= enforce_precedence=True)

Delta(B vs A) = custo de trocar de estilo de roteamento (interleaved -> sequencial)
Delta(C vs B) = custo INCREMENTAL de garantir Π, isolado do efeito acima

Ver paper/plano_pesquisa_reformulacao.md, Seção 13, para os resultados já
obtidos (o custo incremental de Π é quase nulo, ≤0,2% mesmo com dezenas de
furos -- a maior parte do delta vem da troca de estilo de roteamento).

Uso:
    python3 testar_decomposicao_custo.py instances/generated/art_1_hole_sep.txt [outro.txt ...]
"""
import sys
import time
from pathlib import Path
import networkx as nx

_HERE = Path(__file__).resolve()
_PROJECT_ROOT = _HERE.parents[2]
sys.path.insert(0, str(_PROJECT_ROOT / "src"))
from data.load_instances import load_instance  # noqa: E402
import heuristic_core as hc  # noqa: E402


def _seg_key(a, b):
    a = tuple(round(v, 6) for v in a)
    b = tuple(round(v, 6) for v in b)
    return (min(a, b), max(a, b))


def find_owner(seg, positions):
    k = _seg_key(seg.coords[0], seg.coords[1])
    for idx, pol in enumerate(positions):
        coords = list(pol.exterior.coords)
        for i in range(len(coords) - 1):
            if _seg_key(coords[i], coords[i + 1]) == k:
                return idx
    return None


def contar_violacoes(caminho, positions, pares):
    primeiro, ultimo = {}, {}
    for pos_idx, (seg, tag) in enumerate(caminho):
        if tag != "c":
            continue
        owner = find_owner(seg, positions)
        if owner is not None:
            primeiro.setdefault(owner, pos_idx)
            ultimo[owner] = pos_idx
    viol, checados = 0, 0
    for furo, pai in pares:
        if furo not in ultimo or pai not in primeiro:
            continue
        checados += 1
        if ultimo[furo] >= primeiro[pai]:
            viol += 1
    return checados, viol


def testar(fp):
    name, layout = load_instance(fp)
    layout2 = hc.tratar_furos(list(layout))
    layout2 = hc.resolver_intersecoes(layout2)
    positions = hc.clusterizar_quadtree(layout2)
    pares = hc._detectar_precedencia(positions)
    preds = hc._mapa_predecessores(pares)

    G = hc.construir_grafo_mst(positions)
    resultados = {}
    for componente in nx.connected_components(G):
        subgrafo = G.subgraph(componente)
        raiz = hc.escolher_raiz_nearest(subgrafo, positions)
        arvore = hc.construir_arvore_direcionada(subgrafo, raiz)

        # A) original
        t0 = time.time()
        cam_a = hc.reclassificar_tags(hc.cortar_arvore(arvore, raiz))
        t_a = time.time() - t0
        fo_a = hc.calcular_fo(cam_a)
        chk_a, v_a = contar_violacoes(cam_a, positions, pares)

        # B) sequencial, SEM Π
        t0 = time.time()
        ordem_base = list(nx.dfs_preorder_nodes(arvore, raiz))
        cam_b = hc.reclassificar_tags(hc.cortar_por_ordem_sequencial(arvore, ordem_base))
        t_b = time.time() - t0
        fo_b = hc.calcular_fo(cam_b)
        chk_b, v_b = contar_violacoes(cam_b, positions, pares)

        # C) sequencial, COM Π
        t0 = time.time()
        ordem_fix = hc._ordem_respeitando_precedencia(ordem_base, preds)
        cam_c = hc.reclassificar_tags(hc.cortar_por_ordem_sequencial(arvore, ordem_fix))
        t_c = time.time() - t0
        fo_c = hc.calcular_fo(cam_c)
        chk_c, v_c = contar_violacoes(cam_c, positions, pares)

        resultados = dict(fo_a=fo_a, fo_b=fo_b, fo_c=fo_c,
                           v_a=v_a, v_b=v_b, v_c=v_c, chk=chk_a,
                           t_a=t_a, t_b=t_b, t_c=t_c)
        break  # só o maior componente (geralmente único p/ essas instâncias)

    d_estilo = 100.0 * (resultados["fo_b"] - resultados["fo_a"]) / resultados["fo_a"]
    d_prec = 100.0 * (resultados["fo_c"] - resultados["fo_b"]) / resultados["fo_b"]
    d_total = 100.0 * (resultados["fo_c"] - resultados["fo_a"]) / resultados["fo_a"]

    print(f"\n{Path(fp).name}  (pares Π: {len(pares)})")
    print(f"  A) original           FO={resultados['fo_a']:>9.4f}  viol={resultados['v_a']}/{resultados['chk']}  t={resultados['t_a']:.3f}s")
    print(f"  B) sequencial(sem Π)  FO={resultados['fo_b']:>9.4f}  viol={resultados['v_b']}/{resultados['chk']}  t={resultados['t_b']:.3f}s   delta(B-A)={d_estilo:+.2f}%  <- custo de trocar estilo")
    print(f"  C) sequencial+Π       FO={resultados['fo_c']:>9.4f}  viol={resultados['v_c']}/{resultados['chk']}  t={resultados['t_c']:.3f}s   delta(C-B)={d_prec:+.2f}%  <- custo INCREMENTAL de garantir Π")
    print(f"  Total (C vs A): {d_total:+.2f}%")


if __name__ == "__main__":
    for fp in sys.argv[1:]:
        testar(str(_PROJECT_ROOT / fp) if not fp.startswith("/") else fp)
