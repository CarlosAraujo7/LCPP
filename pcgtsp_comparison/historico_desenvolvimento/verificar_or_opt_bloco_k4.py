"""
verificar_or_opt_bloco_k3.py
================================
Extensao de verificar_or_opt_bloco.py (Tarefa #90) para tamanho_bloco=4.
A funcao `or_opt_bloco_uma_rodada_v3` ja e' genérica em `tamanho_bloco` (só
foi testada com k=2 até agora) -- esta verificação confirma que a mesma
prova de correção/janela vale para k=3 antes de usar em produção (mesmo
padrão de rigor: nunca confiar em generalização não testada).
"""
from pathlib import Path
import sys
import time
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "pcgtsp_comparison"))
import networkx as nx
from heuristica_direta_pcgtsp import (
    parse_pcglns, construir_grafo_grupos, construir_arvore_grupos,
    ordem_de_visita_grupos, _viol_ciclica,
)
from dp_selecao_cidade import escolher_cidades_e_fo_dp
from busca_local_v3 import or_opt_bloco_uma_rodada_v3
from verificar_or_opt_bloco import or_opt_bloco_referencia_bruta

PASTA = str(Path(__file__).resolve().parent.parent / "external_tools/pcglns/PCGLNS_PCGTSP")


def main():
    TESTES = ["ESC07", "ESC12", "ESC25", "ESC47", "ESC63", "ESC78", "br17.10", "br17.12",
              "ft53.1", "ft70.1", "kro124p.1", "p43.1", "p43.4",
              "prob.42", "rbg048a", "ry48p.1"]
    discrepancias = 0
    testados = 0
    for nome in TESTES:
        fp = f"{PASTA}/{nome}.pcglns"
        parsed = parse_pcglns(fp)
        G = construir_grafo_grupos(parsed)
        comp = next(iter(nx.connected_components(G)))
        sub = G.subgraph(comp)
        mst = nx.minimum_spanning_tree(sub, weight="weight")
        raiz = parsed["start_group"] if parsed["start_group"] in comp else next(iter(comp))
        arvore = construir_arvore_grupos(mst, raiz)
        pares_comp = [(f, p) for f, p in parsed["pares"] if f in comp and p in comp]
        ordem_inicial = ordem_de_visita_grupos(arvore, raiz, pares_comp)
        matrix = parsed["matrix"]
        n = len(ordem_inicial)
        if n < 10:
            continue
        testados += 1

        cidades, fo0 = escolher_cidades_e_fo_dp(ordem_inicial, parsed)
        cidade_de = dict(zip(ordem_inicial, cidades))

        t0 = time.time()
        o_ref = or_opt_bloco_referencia_bruta(ordem_inicial, cidade_de, matrix, pares_comp, raiz, tamanho_bloco=4)
        t_ref = time.time() - t0
        _, fo_ref = escolher_cidades_e_fo_dp(o_ref, parsed)

        ordem = list(ordem_inicial)
        t0 = time.time()
        for _ in range(15):
            ordem, m = or_opt_bloco_uma_rodada_v3(ordem, cidade_de, matrix, pares_comp, 30.0,
                                                    tamanho_bloco=4, raiz=raiz)
            if not m:
                break
        t_fast = time.time() - t0
        cidades_fast, fo_fast = escolher_cidades_e_fo_dp(ordem, parsed)
        viol_fast = _viol_ciclica(cidades_fast, parsed["city_group"], pares_comp, raiz)

        flag = ""
        if abs(fo_fast - fo_ref) > 1e-6:
            flag = "  <<<< DIVERGIU"
            discrepancias += 1
        print(f"{nome:<10} n={n:<4} fo_ref={fo_ref:>10.1f} (t={t_ref:.2f}s)  "
              f"fo_fast={fo_fast:>10.1f} (t={t_fast:.3f}s)  viol_fast={viol_fast}{flag}")

    print(f"\nTotal divergencias (k=4): {discrepancias}/{testados}")
    return discrepancias


if __name__ == "__main__":
    main()
