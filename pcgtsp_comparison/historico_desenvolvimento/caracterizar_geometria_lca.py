"""
caracterizar_geometria_lca.py
================================
Diagnostico, NAO altera nada em heuristic_core.py. Antes de tentar reescrever
`.distance()`/`.covers()` de `caminha_arvore_hibrida_lca_perf` sem Shapely
(Tarefa #129), precisamos saber, empiricamente, que TIPOS de geometria o
valor `intersecao` (resultado de `pol.intersection(pol_destino)` quando
peso==0, ou `connection` -- uma LineString de 2 pontos por construcao em
graph_routing.py, quando peso!=0) realmente assume na pratica, para decidir
quais casos merecem um caminho rapido em coordenadas cruas e quais devem
cair em fallback exato (Shapely) por serem raros/complexos.

Copia local (NAO reaproveitada em producao) da logica de
`caminha_arvore_hibrida_lca_perf`, instrumentada para registrar, a cada
valor de `info_sucessor` computado, (peso_zero, tipo, n_coords) num
acumulador global.
"""
from __future__ import annotations

import sys
from pathlib import Path
from collections import Counter

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "pcgtsp_comparison"))
_PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(_PROJECT_ROOT / "src"))
from data.load_instances import load_instance  # noqa: E402
import heuristic_core as hc  # noqa: E402
import busca_local_arvore as bla  # noqa: E402
import graph_routing  # noqa: E402
from run_comparison import _detect_precedence_positions  # noqa: E402
from shapely.geometry import Point, LineString  # noqa: E402

GEN_DIR = _PROJECT_ROOT / "instances" / "generated"
ORIG_DIR = _PROJECT_ROOT / "instances" / "original"

STATS = Counter()
EXEMPLOS = {}  # tipo -> um exemplo de coords, para inspecao manual


def _registrar(peso_zero, valor):
    tipo = type(valor).__name__
    n = None
    try:
        if tipo in ("Point", "LineString"):
            n = len(valor.coords)
        elif hasattr(valor, "geoms"):
            n = len(valor.geoms)
    except Exception:
        n = "erro"
    chave = (peso_zero, tipo, n)
    STATS[chave] += 1
    if chave not in EXEMPLOS:
        try:
            if tipo in ("Point", "LineString"):
                EXEMPLOS[chave] = list(valor.coords)
            else:
                EXEMPLOS[chave] = str(valor)[:200]
        except Exception:
            EXEMPLOS[chave] = "<sem coords>"


def _walk(G, raiz, ponto_inicial, pol_cobertos, child_order_fn, pares_por_lca):
    from graph_routing import reordenar_poligono

    successors = list(child_order_fn(G, raiz))
    pares_aqui = pares_por_lca.get(raiz, [])
    if pares_aqui:
        ordem_blocos, ok = hc._ordenar_blocos(raiz, pares_aqui, G)
    else:
        ordem_blocos, ok = [hc._OWN], True

    if not ok:
        # recuo local -- nao exercita o teste de toque, nada a registrar aqui
        import networkx as nx
        desc = nx.descendants(G, raiz)
        desc.add(raiz)
        for n in desc:
            if n != raiz and n not in pol_cobertos:
                pol_cobertos.append(n)
        return

    filhos_bloco = {b for b in ordem_blocos if b is not hc._OWN}
    successors_normais = [s for s in successors if s not in filhos_bloco and s not in pol_cobertos]
    pol = G.nodes[raiz]["poligono"]

    info_sucessor = {}
    for s in successors_normais:
        peso_zero = G.edges[raiz, s]["weight"] == 0
        if peso_zero:
            pol_destino = G.nodes[s]["poligono"]
            valor = pol.intersection(pol_destino)
        else:
            valor = G.edges[raiz, s]["connection"]
        info_sucessor[s] = (peso_zero, valor)
        _registrar(peso_zero, valor)

    ponto_atual = ponto_inicial
    for bloco in ordem_blocos:
        if bloco is hc._OWN:
            coords = reordenar_poligono(pol, ponto_inicial)
            for i in range(len(coords) - 1):
                seg = LineString([Point(coords[i]), Point(coords[i + 1])])
                for s in filter(lambda x: x not in pol_cobertos, successors_normais):
                    peso_zero, intersecao = info_sucessor[s]
                    tocou = (intersecao.distance(Point(seg.coords[1])) < 1e-8
                             or intersecao.covers(Point(seg.coords[0])))
                    if tocou:
                        import networkx as nx
                        desc = nx.descendants(G, s)
                        desc.add(s)
                        if desc:
                            pol_cobertos.append(s)
                            _walk(G.subgraph(desc), s, Point(seg.coords[1]), pol_cobertos,
                                  child_order_fn, pares_por_lca)
            ponto_atual = Point(coords[0])
        else:
            if bloco in pol_cobertos:
                continue
            pol_destino = G.nodes[bloco]["poligono"]
            coords_destino = list(pol_destino.exterior.coords)[:-1]
            from graph_routing import chebyshev_distance
            entrada = min(coords_destino, key=lambda c: chebyshev_distance(ponto_atual, Point(c)))
            entrada_pt = Point(entrada)
            import networkx as nx
            desc = nx.descendants(G, bloco)
            desc.add(bloco)
            pol_cobertos.append(bloco)
            _walk(G.subgraph(desc), bloco, entrada_pt, pol_cobertos, child_order_fn, pares_por_lca)


def main():
    todas = [(fp, "282") for fp in sorted(GEN_DIR.glob("*.txt"))]
    todas += [(fp, "50-packing") for fp in sorted((ORIG_DIR / "packing").glob("*.txt"))]
    todas += [(fp, "50-separated") for fp in sorted((ORIG_DIR / "separated").glob("*.txt"))]

    n_instancias_com_pares = 0
    for fp, conjunto in todas:
        try:
            _, layout_original = load_instance(fp)
            positions = hc.clusterizar_quadtree(hc.resolver_intersecoes(hc.tratar_furos(list(layout_original))))
            pares_pi = _detect_precedence_positions(positions)
            if not pares_pi:
                continue
            n_instancias_com_pares += 1

            G_full_raiz = hc._build_full_graph(positions)
            raiz = hc.escolher_raiz_nearest(G_full_raiz, positions)
            mst, G_full = bla.mst_completa(positions)
            arvore_dir = graph_routing.construir_arvore_direcionada(mst, raiz)
            pares_por_lca = hc._agrupar_pares_por_lca(arvore_dir, pares_pi)

            _walk(arvore_dir, raiz, Point(0, 0), [raiz], hc.child_order_num_filhos, pares_por_lca)
        except Exception as e:
            print(f"[ERRO] {conjunto}/{fp.stem}: {e}", flush=True)

    print(f"\nInstancias com pares_pi>0 processadas: {n_instancias_com_pares}\n")
    print(f"{'peso_zero':<10} {'tipo':<20} {'n_coords/geoms':<15} {'contagem':<10}")
    for (peso_zero, tipo, n), cnt in sorted(STATS.items(), key=lambda kv: -kv[1]):
        print(f"{str(peso_zero):<10} {tipo:<20} {str(n):<15} {cnt:<10}")
    print("\nExemplos (uma amostra por categoria):")
    for chave, ex in EXEMPLOS.items():
        print(f"  {chave}: {ex}")


if __name__ == "__main__":
    main()
