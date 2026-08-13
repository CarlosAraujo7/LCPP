"""
validar_perf_lca.py
=====================
Tarefa #127 do plano: valida, ANTES de adotar em qualquer resultado do
artigo, que `caminha_arvore_hibrida_lca_perf`/`cortar_arvore_hibrida_
precedencia_v2_perf` (heuristic_core.py) produzem exatamente o mesmo
resultado que as versoes originais (nunca modificadas) -- a unica mudanca
pretendida e velocidade (hoisting de `pol.intersection` para fora do loop
de segmentos), nao comportamento.

Metodologia: para cada instancia (282 proprias + 50 de literatura),
constroi positions/raiz/pares_pi pela MESMA rota que busca_local_arvore.py
usa (fabricar_avaliador), gera duas topologias de arvore distintas por
instancia (a MST completa inicial, e uma versao perturbada via
`perturbar()`, para nao validar sobre uma unica topologia), e -- apenas
para instancias com pares_pi>0 (unico caso em que a funcao otimizada e
sequer chamada; caso contrario o dispatch usa `cortar_arvore`, intocada)
-- chama `cortar_arvore_hibrida_precedencia_v2` e a variante `_perf` com
EXATAMENTE os mesmos argumentos, comparando:
  (a) FO recomputada do zero (hc.calcular_fo) -- exige diferenca 0,00;
  (b) numero de segmentos de corte ('c'/'x' apos reclassificar_tags) --
      exige contagem identica;
  (c) o proprio caminho de cortes (mesma sequencia de arestas fisicas).

Uso: python3 validar_perf_lca.py <ini> <fim> <saida.csv> [--conjunto=282|50]
"""
from __future__ import annotations

import sys
import csv
import random
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "pcgtsp_comparison"))
_PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(_PROJECT_ROOT / "src"))
from data.load_instances import load_instance  # noqa: E402
import heuristic_core as hc  # noqa: E402
import busca_local_arvore as bla  # noqa: E402
from run_comparison import _detect_precedence_positions  # noqa: E402

GEN_DIR = _PROJECT_ROOT / "instances" / "generated"
ORIG_DIR = _PROJECT_ROOT / "instances" / "original"

FIELDNAMES = ["conjunto", "instance", "n_polygons", "n_pares_pi", "topologia",
              "fo_v1", "fo_v2", "diff_fo", "n_cortes_v1", "n_cortes_v2",
              "caminho_identico", "erro"]


def _caminho_chave(caminho):
    def key(seg, tag):
        if not hasattr(seg, "coords"):
            return (tag, None)
        a = tuple(round(v, 6) for v in seg.coords[0])
        b = tuple(round(v, 6) for v in seg.coords[1])
        return (tag, a, b)
    return tuple(key(seg, tag) for seg, tag in caminho)


def valida_uma(fp: Path, conjunto: str, rows_out: list):
    nome = fp.stem
    _, layout_original = load_instance(fp)
    positions = hc.clusterizar_quadtree(hc.resolver_intersecoes(hc.tratar_furos(list(layout_original))))
    pares_pi = _detect_precedence_positions(positions)

    n_pares = len(pares_pi)
    if n_pares == 0:
        # dispatch usa cortar_arvore original, intocada -- nada a validar aqui
        rows_out.append({"conjunto": conjunto, "instance": nome, "n_polygons": len(positions),
                          "n_pares_pi": 0, "topologia": "n/a (sem precedencia)",
                          "fo_v1": "", "fo_v2": "", "diff_fo": "", "n_cortes_v1": "",
                          "n_cortes_v2": "", "caminho_identico": "", "erro": ""})
        return

    G_full_raiz = hc._build_full_graph(positions)
    raiz = hc.escolher_raiz_nearest(G_full_raiz, positions)
    avaliador_v1 = bla.fabricar_avaliador(positions, raiz, pares_pi, hc.child_order_num_filhos)

    mst, G_full = bla.mst_completa(positions)
    rng = random.Random(42)

    topologias = {"mst_inicial": mst, "perturbada": bla.perturbar(mst, G_full, m_trocas=2, rng=rng)}

    for topo_nome, arvore_G in topologias.items():
        try:
            arvore_dir = __import__("graph_routing").construir_arvore_direcionada(arvore_G, raiz)
            caminho_v1_raw = hc.cortar_arvore_hibrida_precedencia_v2(
                arvore_dir, raiz, pares_pi, hc.child_order_num_filhos
            )
            caminho_v2_raw = hc.cortar_arvore_hibrida_precedencia_v2_perf(
                arvore_dir, raiz, pares_pi, hc.child_order_num_filhos
            )
            c1 = hc.reclassificar_tags(caminho_v1_raw)
            c2 = hc.reclassificar_tags(caminho_v2_raw)
            fo1 = hc.calcular_fo(c1)
            fo2 = hc.calcular_fo(c2)
            n_cortes_1 = sum(1 for _, t in c1 if t == "c")
            n_cortes_2 = sum(1 for _, t in c2 if t == "c")
            identico = _caminho_chave(c1) == _caminho_chave(c2)
            rows_out.append({
                "conjunto": conjunto, "instance": nome, "n_polygons": len(positions),
                "n_pares_pi": n_pares, "topologia": topo_nome,
                "fo_v1": fo1, "fo_v2": fo2, "diff_fo": abs(fo1 - fo2),
                "n_cortes_v1": n_cortes_1, "n_cortes_v2": n_cortes_2,
                "caminho_identico": identico, "erro": "",
            })
        except Exception as e:
            rows_out.append({"conjunto": conjunto, "instance": nome, "n_polygons": len(positions),
                              "n_pares_pi": n_pares, "topologia": topo_nome,
                              "fo_v1": "", "fo_v2": "", "diff_fo": "", "n_cortes_v1": "",
                              "n_cortes_v2": "", "caminho_identico": "", "erro": str(e)})


def main():
    ini, fim, saida_path = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    conjunto_filtro = None
    for a in sys.argv[4:]:
        if a.startswith("--conjunto="):
            conjunto_filtro = a.split("=", 1)[1]

    todas = []
    if conjunto_filtro in (None, "282"):
        todas += [(fp, "282") for fp in sorted(GEN_DIR.glob("*.txt"))]
    if conjunto_filtro in (None, "50"):
        todas += [(fp, "50-packing") for fp in sorted((ORIG_DIR / "packing").glob("*.txt"))]
        todas += [(fp, "50-separated") for fp in sorted((ORIG_DIR / "separated").glob("*.txt"))]

    lote = todas[ini:fim]
    saida = Path(saida_path)
    ja_feito = set()
    if saida.exists():
        with open(saida) as f:
            for row in csv.DictReader(f):
                ja_feito.add((row["conjunto"], row["instance"]))

    precisa_header = not saida.exists()
    with open(saida, "a", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDNAMES)
        if precisa_header:
            w.writeheader()
        for fp, conjunto in lote:
            if (conjunto, fp.stem) in ja_feito:
                continue
            rows_out = []
            try:
                valida_uma(fp, conjunto, rows_out)
            except Exception as e:
                rows_out = [{"conjunto": conjunto, "instance": fp.stem, "n_polygons": "",
                             "n_pares_pi": "", "topologia": "erro_setup", "fo_v1": "", "fo_v2": "",
                             "diff_fo": "", "n_cortes_v1": "", "n_cortes_v2": "",
                             "caminho_identico": "", "erro": str(e)}]
            for row in rows_out:
                w.writerow(row)
            f.flush()
            resumo = "; ".join(
                f"{r['topologia']}:diff={r['diff_fo']!r},igual={r['caminho_identico']!r},erro={r['erro']!r}"
                for r in rows_out
            )
            print(f"[{conjunto}] {fp.stem:<35} {resumo}", flush=True)
    print(f"Lote [{ini}:{fim}] ({conjunto_filtro or 'todos'}) concluido -> {saida}")


if __name__ == "__main__":
    main()
