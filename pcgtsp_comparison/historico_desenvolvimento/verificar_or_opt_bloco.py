"""
verificar_or_opt_bloco.py
============================
Tarefa #90: verifica `or_opt_bloco_uma_rodada_v3` (busca_local_v3.py) contra
uma referencia gerar-e-testar EXAUSTIVA, usando a MESMA estrategia de
varredura (passada completa de `i`, aplica a melhor melhoria em cada posicao,
sem parar cedo -- mesmo padrao ja verificado de `or_opt_uma_rodada_v3`) para
isolar o teste em "a janela [L,R] acerta o mesmo conjunto de candidatos
factiveis que a checagem exaustiva?", sem confundir com diferenca de
estrategia de busca (erro cometido na 1a tentativa desta verificacao -- ver
docstring da funcao no modulo).
"""
from pathlib import Path
import sys
import time
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "pcgtsp_comparison"))
import networkx as nx
from heuristica_direta_pcgtsp import (
    parse_pcglns, construir_grafo_grupos, construir_arvore_grupos,
    ordem_de_visita_grupos, _dist, INF, _ordem_e_factivel_ciclica, _viol_ciclica,
)
from dp_selecao_cidade import escolher_cidades_e_fo_dp
from busca_local_v3 import _rotacionar, or_opt_bloco_uma_rodada_v3

PASTA = str(Path(__file__).resolve().parent.parent / "external_tools/pcglns/PCGLNS_PCGTSP")


def or_opt_bloco_referencia_bruta(ordem, cidade_de, matrix, pares, raiz, tamanho_bloco=2, rodadas=15):
    """Gerar-e-testar exaustivo, MESMA estrategia (passada completa de `i`,
    melhor `j` por posicao, sem break cedo) do `or_opt_bloco_uma_rodada_v3`
    -- so' que sem a janela [L,R], testando TODO `j` e validando cada
    candidato via a checagem canonica exaustiva."""
    ordem = _rotacionar(list(ordem), raiz)
    n = len(ordem)
    k = tamanho_bloco
    for _ in range(rodadas):
        melhorou_nesta_passada = False
        for i in range(1, n - k + 1):
            bloco = ordem[i:i + k]
            if raiz in bloco:
                continue
            sem_bloco = ordem[:i] + ordem[i + k:]
            custo_velho_total = sum(_dist(matrix, cidade_de[ordem[t]], cidade_de[ordem[(t + 1) % n]])
                                     for t in range(n))
            melhor_delta, melhor_cand = 0.0, None
            for j in range(len(sem_bloco)):
                candidata = sem_bloco[:j + 1] + bloco + sem_bloco[j + 1:]
                if candidata == ordem:
                    continue
                custo_novo_total = sum(_dist(matrix, cidade_de[candidata[t]], cidade_de[candidata[(t + 1) % n]])
                                        for t in range(n))
                delta = custo_novo_total - custo_velho_total
                if delta < melhor_delta - 1e-9 and _ordem_e_factivel_ciclica(candidata, pares, raiz):
                    melhor_delta = delta
                    melhor_cand = candidata
            if melhor_cand is not None:
                ordem = melhor_cand
                melhorou_nesta_passada = True
        if not melhorou_nesta_passada:
            break
    return ordem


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
        if n < 6:
            continue
        testados += 1

        cidades, fo0 = escolher_cidades_e_fo_dp(ordem_inicial, parsed)
        cidade_de = dict(zip(ordem_inicial, cidades))

        t0 = time.time()
        o_ref = or_opt_bloco_referencia_bruta(ordem_inicial, cidade_de, matrix, pares_comp, raiz, tamanho_bloco=2)
        t_ref = time.time() - t0
        _, fo_ref = escolher_cidades_e_fo_dp(o_ref, parsed)

        ordem = list(ordem_inicial)
        t0 = time.time()
        for _ in range(15):
            ordem, m = or_opt_bloco_uma_rodada_v3(ordem, cidade_de, matrix, pares_comp, 30.0,
                                                    tamanho_bloco=2, raiz=raiz)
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

    print(f"\nTotal divergencias: {discrepancias}/{testados}")
    return discrepancias


if __name__ == "__main__":
    main()
