"""
Busca local (fase 2b): adiciona 2-opt (inversao de segmento) ao Or-opt da
fase 2a, com avaliacao de custo CORRETA para matriz assimetrica -- recalcula
o custo do segmento invertido inteiro (O(tamanho do segmento) por candidato).

CORRECAO (v2): a ordem de grupos e' um CICLO, nao uma lista linear -- os
vizinhos de fronteira ("antes" de i, "depois" de j) precisam envolver
(wrap-around) quando i=0 ou j=n-1. A versao anterior tratava esses casos como
"sem vizinho" (None), o que deixava a aresta de wrap-around FORA da conta de
custo -- permitindo que 2-opt aceitasse movimentos que na verdade
introduziam um arco proibido (INF) exatamente nessa aresta нечchecada.
Corrigido: "antes" e "depois" agora sempre envolvem via `% n`; o unico caso
descartado e' quando o segmento seria o ciclo inteiro (i=0 e j=n-1), que e'
degenerado (nao ha nada "fora" do segmento).
"""
import sys
import time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "pcgtsp_comparison"))
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))
import networkx as nx
from heuristica_direta_pcgtsp import (
    parse_pcglns, construir_grafo_grupos, construir_arvore_grupos,
    ordem_de_visita_grupos, resolver_direto, _dist, INF, _ordem_e_factivel_ciclica,
    _viol_ciclica,
)
from dp_selecao_cidade import escolher_cidades_e_fo_dp
from or_opt_grupos_v2 import or_opt_uma_rodada

PASTA = (Path(__file__).resolve().parent.parent / "external_tools/pcglns/PCGLNS_PCGTSP")


def _custo_segmento(ordem, cidade_de, matrix, i, j):
    """Soma dist(ordem[i],ordem[i+1]) + ... + dist(ordem[j-1],ordem[j]),
    SEM wrap-around (i<=j dentro dos limites, segmento contiguo linear)."""
    total = 0.0
    for k in range(i, j):
        d = _dist(matrix, cidade_de[ordem[k]], cidade_de[ordem[k + 1]])
        if d == INF:
            return INF
        total += d
    return total


def two_opt_uma_rodada(ordem_grupos, cidade_de, matrix, pares, time_limit, max_seg=None, raiz=None):
    t0 = time.time()
    ordem = list(ordem_grupos)
    n = len(ordem)
    if n < 4:
        return ordem, False
    if raiz is None:
        raiz = ordem[0]  # fallback p/ chamadas antigas -- nao deveria ser usado no pipeline atual
    if max_seg is None:
        max_seg = n
    melhorou_algo = False
    melhorou_nesta_passada = True
    while melhorou_nesta_passada and time.time() - t0 < time_limit:
        melhorou_nesta_passada = False
        for i in range(n - 1):
            if time.time() - t0 > time_limit:
                break
            for j in range(i + 1, min(n, i + max_seg)):
                if i == 0 and j == n - 1:
                    continue  # segmento = ciclo inteiro, degenerado -- pula

                idx_antes = (i - 1) % n
                idx_depois = (j + 1) % n
                antes = ordem[idx_antes]
                depois = ordem[idx_depois]
                # se antes/depois caem DENTRO de [i,j] (por causa do wrap-around
                # em ciclos pequenos), o movimento nao faz sentido -- pula
                if i <= idx_antes <= j or i <= idx_depois <= j:
                    continue

                custo_antigo = (_custo_segmento(ordem, cidade_de, matrix, i, j)
                                + _dist(matrix, cidade_de[antes], cidade_de[ordem[i]])
                                + _dist(matrix, cidade_de[ordem[j]], cidade_de[depois]))
                if custo_antigo == INF:
                    continue  # estado atual ja inviavel aqui (nao deveria acontecer)

                segmento_invertido = ordem[i:j + 1][::-1]
                candidata = ordem[:i] + segmento_invertido + ordem[j + 1:]
                custo_novo = (_custo_segmento(candidata, cidade_de, matrix, i, j)
                              + _dist(matrix, cidade_de[antes], cidade_de[candidata[i]])
                              + _dist(matrix, cidade_de[candidata[j]], cidade_de[depois]))

                if custo_novo < custo_antigo - 1e-9 and _ordem_e_factivel_ciclica(candidata, pares, raiz):
                    ordem = candidata
                    melhorou_algo = True
                    melhorou_nesta_passada = True
                    break
            if melhorou_nesta_passada:
                break
    return ordem, melhorou_algo


def resolver_com_busca_local_v2(path, time_budget=3.0, max_ciclos=6):
    t0 = time.time()
    parsed = parse_pcglns(path)
    G = construir_grafo_grupos(parsed)
    fo_total, tour_total = 0.0, []
    matrix = parsed["matrix"]
    viol = 0

    for comp in nx.connected_components(G):
        sub = G.subgraph(comp)
        mst = nx.minimum_spanning_tree(sub, weight="weight")
        raiz = parsed["start_group"] if parsed["start_group"] in comp else next(iter(comp))
        arvore = construir_arvore_grupos(mst, raiz)
        pares_comp = [(f, p) for f, p in parsed["pares"] if f in comp and p in comp]
        ordem_grupos = ordem_de_visita_grupos(arvore, raiz, pares_comp)

        cidades, fo = escolher_cidades_e_fo_dp(ordem_grupos, parsed)
        cidade_de = dict(zip(ordem_grupos, cidades))

        for _ in range(max_ciclos):
            if time.time() - t0 > time_budget:
                break
            restante = time_budget - (time.time() - t0)
            ordem_grupos, m1 = or_opt_uma_rodada(
                ordem_grupos, cidade_de, matrix, pares_comp, restante / 2, raiz=raiz)
            cidades, fo = escolher_cidades_e_fo_dp(ordem_grupos, parsed)
            cidade_de = dict(zip(ordem_grupos, cidades))

            restante = time_budget - (time.time() - t0)
            if restante <= 0:
                break
            ordem_grupos, m2 = two_opt_uma_rodada(
                ordem_grupos, cidade_de, matrix, pares_comp, restante / 2, raiz=raiz)
            cidades, fo = escolher_cidades_e_fo_dp(ordem_grupos, parsed)
            cidade_de = dict(zip(ordem_grupos, cidades))

            if not m1 and not m2:
                break

        fo_total += fo
        tour_total.extend(cidades)
        # CORRECAO (06/08/2026): checagem por componente, rotacionada pra raiz
        # (ver _ordem_e_factivel_ciclica / Secao 28.4 do plano).
        viol += _viol_ciclica(cidades, parsed["city_group"], pares_comp, raiz)

    t_total = time.time() - t0

    return {"fo": fo_total, "tour": tour_total, "viol": viol, "t": t_total}


if __name__ == "__main__":
    testes = sys.argv[1:] or ["ESC07", "ESC12", "ESC78", "ft53.2", "rbg109a", "ry48p.4"]
    for nome in testes:
        fp = PASTA / f"{nome}.pcglns"
        r0 = resolver_direto(str(fp))
        rl = resolver_com_busca_local_v2(str(fp), time_budget=4.0, max_ciclos=6)
        ganho = 100 * (r0["fo"] - rl["fo"]) / r0["fo"]
        print(f"{nome:<12} guloso={r0['fo']:>10.1f}  com_busca_local_v2={rl['fo']:>10.1f}  "
              f"ganho={ganho:>6.2f}%  viol={rl['viol']}  t={rl['t']:.2f}s")
