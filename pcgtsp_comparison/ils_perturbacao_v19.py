"""
ils_perturbacao_v19.py
========================
Variante rapida do v18 pra teste de spot-check: validacao completa do v18
(33x10 seeds) mostrou resultado misto -- p43.2 melhora MUITO (37,51%->
18,93%), mas comparado pareado por execucao fica desfavoravel (p=6,12e-4,
130 execucoes piores vs 93 melhores) e a familia kro124p (2/3/4, que
restartam ocasionalmente mesmo sem serem bimodais) paga custo real e
consistente (kro124p.4: -2,72%; kro124p.2: -0,92%; kro124p.3: -0,62%).

Diagnostico: o design "sonda-depois-decide" SEMPRE paga o preco de 2 ciclos
de restart no limiar agressivo (15) antes de decidir, mesmo quando o
componente NAO e bimodal -- isso so' e' de fato gratis pra componentes que
NUNCA restartam dentro do orcamento (kro124p.1, ESC07/12, br17.10/12).
Componentes que restartam ocasionalmente mas nao sao bimodais (kro124p.2/3/4)
pagam o imposto da sondagem sem nunca receber o beneficio compensador.

Teste rapido: FALHAS_PARA_RESTART_SONDA sobe de 15 para 25 (mais perto do
padrao 40, imposto menor pra quem nao precisa), mantendo tudo o resto igual
(N_SONDAGENS=2, LIMIAR_BIMODAL=0,25, BIMODAL=12). p43.2 tem tentativas
baratas (~0,04s cada) entao ainda deve conseguir 2 ciclos de 25 falhas
dentro dos 3s: so' spot-check nas 5 instancias criticas (kro124p.2/3/4,
p43.2, p43.3) pra ver se recupera o custo do kro124p sem perder o ganho
do p43.2, antes de decidir se vale validar nas 33 completas.
"""
import random
import sys
import time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "pcgtsp_comparison"))
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))
import networkx as nx
from heuristica_direta_pcgtsp import (
    parse_pcglns, construir_grafo_grupos, construir_arvore_grupos,
    ordem_de_visita_grupos, resolver_direto, _dist, INF, _viol_ciclica,
)
from dp_selecao_cidade import escolher_cidades_e_fo_dp
from busca_local_v3 import double_bridge_v2
from ils_perturbacao_v6 import _otimizar_ate_convergir_v3
from ils_perturbacao_v12 import _otimizar_ate_convergir_v5

PASTA = (Path(__file__).resolve().parent.parent / "external_tools/pcglns/PCGLNS_PCGTSP")

POOL_SIZE = 4
FALHAS_PARA_RESTART_SONDA = 25  # era 15 no v18
FALHAS_PARA_RESTART_PADRAO = 40
FALHAS_PARA_RESTART_BIMODAL = 12
LIMIAR_BIMODAL = 0.25
N_SONDAGENS = 2


def resolver_com_ils_v19(path, time_budget=3.0, seed=0):
    t0 = time.time()
    rng = random.Random(seed)
    parsed = parse_pcglns(path)
    G = construir_grafo_grupos(parsed)
    fo_total, tour_total = 0.0, []
    n_aceitas, n_tentadas, n_restarts, n_ancoras_criadas = 0, 0, 0, 0
    viol = 0
    n_comps_bimodais_detectados = 0

    for comp in nx.connected_components(G):
        sub = G.subgraph(comp)
        mst = nx.minimum_spanning_tree(sub, weight="weight")
        raiz = parsed["start_group"] if parsed["start_group"] in comp else next(iter(comp))
        arvore = construir_arvore_grupos(mst, raiz)
        pares_comp = [(f, p) for f, p in parsed["pares"] if f in comp and p in comp]
        ordem_inicial = ordem_de_visita_grupos(arvore, raiz, pares_comp)

        t_comp0 = time.time()
        ordem_partida, cidades_partida, fo_partida = _otimizar_ate_convergir_v3(
            ordem_inicial, parsed, pares_comp, 5.0, raiz=raiz)

        pool = [(ordem_partida, cidades_partida, fo_partida)]

        ordem_trabalho, cidades_trabalho, fo_trabalho = ordem_partida, cidades_partida, fo_partida
        ordem_melhor, cidades_melhor, fo_melhor = ordem_partida, cidades_partida, fo_partida

        falhas_para_restart = FALHAS_PARA_RESTART_SONDA
        decisao_tomada = False
        resultados_por_ciclo = []
        falhas_consecutivas = 0
        while time.time() - t_comp0 < time_budget:
            nova_ordem = double_bridge_v2(ordem_trabalho, pares_comp, rng, raiz=raiz)
            if nova_ordem is None:
                falhas_consecutivas += 1
            else:
                n_tentadas += 1
                restante = max(time_budget - (time.time() - t_comp0), 0.05)
                try:
                    ordem_cand, cidades_cand, fo_cand = _otimizar_ate_convergir_v5(
                        nova_ordem, parsed, pares_comp, min(restante, 5.0), raiz=raiz)
                    falhou = False
                except RuntimeError:
                    falhou = True

                if not falhou and fo_cand < fo_trabalho - 1e-9:
                    ordem_trabalho, cidades_trabalho, fo_trabalho = ordem_cand, cidades_cand, fo_cand
                    n_aceitas += 1
                    falhas_consecutivas = 0
                    if fo_trabalho < fo_melhor - 1e-9:
                        ordem_melhor, cidades_melhor, fo_melhor = ordem_trabalho, cidades_trabalho, fo_trabalho
                else:
                    falhas_consecutivas += 1

            if falhas_consecutivas > 0 and falhas_consecutivas % falhas_para_restart == 0:
                n_restarts += 1
                resultados_por_ciclo.append(fo_trabalho)
                if not decisao_tomada and len(resultados_por_ciclo) >= N_SONDAGENS:
                    espalhamento = (max(resultados_por_ciclo) - min(resultados_por_ciclo)) / min(resultados_por_ciclo)
                    decisao_tomada = True
                    if espalhamento >= LIMIAR_BIMODAL:
                        falhas_para_restart = FALHAS_PARA_RESTART_BIMODAL
                        n_comps_bimodais_detectados += 1
                    else:
                        falhas_para_restart = FALHAS_PARA_RESTART_PADRAO

                if len(pool) < POOL_SIZE and time.time() - t_comp0 < time_budget:
                    idx_nova_ancora = len(pool)
                    forca_min = 2 + 4 * (idx_nova_ancora - 1)
                    forca_max = forca_min + 3
                    base = ordem_partida
                    for _ in range(rng.randint(forca_min, forca_max)):
                        kicked = double_bridge_v2(base, pares_comp, rng, raiz=raiz)
                        if kicked is not None:
                            base = kicked
                    restante = max(time_budget - (time.time() - t_comp0), 0.05)
                    nova_ancora = _otimizar_ate_convergir_v3(
                        base, parsed, pares_comp, min(restante, 3.0), raiz=raiz)
                    pool.append(nova_ancora)
                    n_ancoras_criadas += 1
                    escolhida = nova_ancora
                else:
                    escolhida = pool[n_restarts % len(pool)]
                ordem_trabalho, cidades_trabalho, fo_trabalho = escolhida
                falhas_consecutivas = 0

        fo_total += fo_melhor
        tour_total.extend(cidades_melhor)
        viol += _viol_ciclica(cidades_melhor, parsed["city_group"], pares_comp, raiz)

    t_total = time.time() - t0

    return {"fo": fo_total, "tour": tour_total, "viol": viol, "t": t_total,
            "perturbacoes_tentadas": n_tentadas, "perturbacoes_aceitas": n_aceitas,
            "restarts": n_restarts, "ancoras_criadas": n_ancoras_criadas,
            "comps_bimodais_detectados": n_comps_bimodais_detectados}


if __name__ == "__main__":
    testes = sys.argv[1:] or ["p43.2", "p43.3"]
    for nome in testes:
        fp = PASTA / f"{nome}.pcglns"
        r0 = resolver_direto(str(fp))
        rl = resolver_com_ils_v19(str(fp), time_budget=3.0)
        ganho = 100 * (r0["fo"] - rl["fo"]) / r0["fo"]
        print(f"{nome:<10} guloso={r0['fo']:>10.1f}  ils_v19={rl['fo']:>10.1f}  ganho={ganho:>6.2f}%  "
              f"viol={rl['viol']}  restarts={rl['restarts']}  ancoras={rl['ancoras_criadas']}  "
              f"bimodal_detectado={rl['comps_bimodais_detectados']}  t={rl['t']:.2f}s")
