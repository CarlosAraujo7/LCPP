"""
Correcao do or_opt_grupos.py: a versao anterior calculava o delta de custo
por SUBTRACAO (custo_insere - custo_remove), o que e' inseguro quando ha
arcos proibidos (-1 -> INF na matriz) envolvidos -- "INF - INF" ou
"finito - INF" produz valores que PARECEM uma melhora gigante (ex.:
custo_remove = -INF faz delta = +INF, mas custo_insere = -INF faz
delta = -INF, sendo aceito como "otimo" quando na verdade o movimento criou
uma arma proibida na posicao de insercao). Corrigido: qualquer aresta NOVA
(d_ab, d_cg, d_gd) que seja INF descarta o candidato imediatamente, antes de
qualquer conta.

CORRECAO 2 (06/08/2026, persistida no projeto -- este arquivo antes so
existia em /outputs, fora do projeto versionado, Secao 28.4 do plano):
a checagem de factibilidade usava `_ordem_e_factivel` bruta (indice de
lista), mas `ordem_grupos` e' um CICLO ancorado no grupo inicial -- depois
de mexidas repetidas o grupo inicial pode nao estar mais no indice 0, e a
checagem bruta passa a validar uma rotacao arbitraria do ciclo, nao a ordem
real. Trocado por `_ordem_e_factivel_ciclica(..., raiz)`, que rotaciona
antes de checar. Bug achado via verificacao cruzada com OR-tools CP-SAT
(uma solucao "aceita" pela checagem antiga se revelou factivelmente
impossivel quando reavaliada com uma cota inferior exata).
"""
import sys
import time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "pcgtsp_comparison"))
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))
from heuristica_direta_pcgtsp import _dist, INF, _ordem_e_factivel_ciclica


def or_opt_uma_rodada(ordem_grupos, cidade_de, matrix, pares, time_limit, raiz=None):
    t0 = time.time()
    ordem = list(ordem_grupos)
    n = len(ordem)
    if raiz is None:
        raiz = ordem[0]  # fallback p/ chamadas antigas -- nao deveria ser usado no pipeline atual
    melhorou_algo = False
    melhorou_nesta_passada = True
    while melhorou_nesta_passada and time.time() - t0 < time_limit:
        melhorou_nesta_passada = False
        for i in range(n):
            if time.time() - t0 > time_limit:
                break
            g = ordem[i]
            a = ordem[i - 1] if i > 0 else ordem[-1]
            b = ordem[(i + 1) % n]
            if a == g or b == g:
                continue

            d_ag = _dist(matrix, cidade_de[a], cidade_de[g])
            d_gb = _dist(matrix, cidade_de[g], cidade_de[b])
            d_ab = _dist(matrix, cidade_de[a], cidade_de[b])
            if d_ab == INF:
                continue  # remover g deixaria buraco inviavel -- nao mexe em g
            custo_remove = d_ag + d_gb - d_ab

            sem_g = ordem[:i] + ordem[i + 1:]
            melhor_delta, melhor_pos = 0.0, None
            for j in range(len(sem_g)):
                c = sem_g[j]
                d = sem_g[(j + 1) % len(sem_g)]
                if c == g or d == g:
                    continue
                d_cg = _dist(matrix, cidade_de[c], cidade_de[g])
                d_gd = _dist(matrix, cidade_de[g], cidade_de[d])
                if d_cg == INF or d_gd == INF:
                    continue  # insercao aqui criaria arco proibido -- descarta
                d_cd = _dist(matrix, cidade_de[c], cidade_de[d])
                custo_insere = d_cg + d_gd - d_cd
                delta = custo_insere - custo_remove
                if delta < melhor_delta - 1e-9:
                    candidata = sem_g[:j + 1] + [g] + sem_g[j + 1:]
                    if _ordem_e_factivel_ciclica(candidata, pares, raiz):
                        melhor_delta, melhor_pos = delta, candidata
            if melhor_pos is not None:
                ordem = melhor_pos
                melhorou_algo = True
                melhorou_nesta_passada = True
    return ordem, melhorou_algo
