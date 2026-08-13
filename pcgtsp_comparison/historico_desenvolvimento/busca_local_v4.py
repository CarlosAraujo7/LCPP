"""
busca_local_v4.py
====================
Continuacao do busca_local_v3.py (Carlos: "pode testar mais maneiras de
otimizacao", apos a familia de mecanismo de restart/sondagem v14-v21 ter
esgotado o retorno). kro124p.1/2/3 continuam com gap de dois digitos mesmo
apos toda a melhoria de v8-v19 -- nunca foram atacados por um OPERADOR
novo, so' por ajuste de quando/quanto restartar. Candidato mencionado
varias vezes na documentacao mas nunca implementado: "3-opt restrito".

Em vez de 3-opt geral (7 tipos de reconexao, complexo de verificar sob
precedencia), esta e' uma extensao BEM ESCOPADA do Or-opt de bloco ja
verificado (busca_local_v3.or_opt_bloco_uma_rodada_v3): alem de realocar o
bloco MANTENDO sua ordem interna (unica opcao ate agora), tambem tenta
realoca-lo INVERTIDO (ordem interna revertida). E' um movimento
estruturalmente novo -- nao alcancavel por 2-opt (que reverte um segmento
mas nao o desloca) nem pelo Or-opt de bloco atual (desloca mas nunca
reverte) -- e e' o analogo, no espaco de grupos, ao que a literatura de
VRP costuma chamar de "or-opt com reversao" ou um caso restrito de 3-opt
(3 arestas removidas: as 2 que isolam o bloco na posicao original + a que
e' cortada na insercao; a diferenca pro or-opt comum e' so' a orientacao
do bloco reinserido).

PROVA DE CORRECAO (extensao cuidadosa do argumento ja usado pro bloco
comum -- a parte NOVA e' o paragrafo final, o resto e' identico):

O bloco B=[g_1..g_k] e' removido e reinserido INTEIRO em outra posicao,
igual ao or-opt de bloco comum -- um grupo externo h com um par direto
tocando QUALQUER g_i do bloco so' pode ficar de um lado do bloco inteiro
(nunca "no meio dele"), entao a janela de insercao [L,R] (uniao dos
predecessores/sucessores diretos de TODOS os membros do bloco) e' EXATAMENTE
a mesma, valida pras duas orientacoes -- a janela so' depende de QUAIS
grupos estao no bloco (like um conjunto), nao da ordem interna deles.

A UNICA diferenca de FACTIBILIDADE: no or-opt comum, a ordem interna do
bloco e' copiada sem alteracao da ordem de entrada (que ja e' Pi-factivel
por construcao) -- entao qualquer par de precedencia com AMBOS os extremos
DENTRO do bloco continua respeitado automaticamente. Se o bloco for
inserido INVERTIDO, qualquer par assim (ambos extremos dentro do bloco)
teria sua ordem relativa FLIPADA -- violacao. Fix: antes de permitir a
orientacao invertida pra um bloco candidato, checa explicitamente se ha'
algum par de `pares` com os dois extremos dentro do conjunto do bloco; se
houver, esse bloco especifico so' pode ser testado na orientacao original
(exatamente como o or-opt de bloco comum ja faz hoje); se nao houver
nenhum par interno, as DUAS orientacoes sao igualmente seguras (em termos
de Pi) e ambas sao avaliadas, escolhendo a de menor custo.

BUG ENCONTRADO EM AUTOVERIFICACAO (07/08/2026, ANTES de promover a versao
pro pipeline -- exatamente o motivo de nunca pular a verificacao mesmo sob
pressao de tempo): a 1a versao desta funcao computava o delta de custo da
orientacao invertida usando SO' as 2 arestas de fronteira (aresta-antes +
aresta-depois do bloco), assumindo implicitamente que o custo INTERNO do
bloco (arestas entre g_1-g_2, g_2-g_3, etc.) e' o MESMO nas duas
orientacoes -- valido SE a matriz de distancia for simetrica, mas a matriz
do PCGTSPLIB usada aqui e' ASSIMETRICA (`dist(5,7)=423` vs `dist(7,5)=1072`
na ESC07, por exemplo -- confirmado por instrumentacao ao vivo, nao so'
leitura de codigo). Sintoma: a funcao entrava em CICLO INFINITO (aplicava
"melhoria" de -488, mas o custo total REAL do tour aumentava +161 -- a
"melhoria" era ilusoria, aplicar-e-desaplicar o mesmo par de movimentos
parecia sempre compensador pro codigo, nunca convergindo). Fix: o custo
INTERNO do bloco (soma das arestas entre elementos consecutivos) e'
recomputado explicitamente nas duas direcoes (`_custo_interno_bloco`) e a
DIFERENCA entre elas soma-se ao delta de fronteira antes de comparar --
mesmo principio ja usado (corretamente, desde o inicio) pelo 2-opt v3
(`_custo_segmento` recomputa o segmento revertido inteiro, nunca assume
invariancia). Reverificado apos o fix: 0 divergencias/ciclos (ver
`verificar_or_opt_bloco_invertido.py`).

Mesmo escopo excluido do bloco comum, pelo mesmo motivo: blocos que
incluiriam a raiz sao pulados (i comeca em 1).
"""
import sys
import time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "pcgtsp_comparison"))
from heuristica_direta_pcgtsp import _dist, INF  # noqa: E402
from busca_local_v3 import _rotacionar, _preds_succs  # noqa: E402


def or_opt_bloco_invertido_uma_rodada_v3(ordem_grupos, cidade_de, matrix, pares, time_limit,
                                          tamanho_bloco=2, raiz=None):
    """Identica a `or_opt_bloco_uma_rodada_v3`, mas em cada posicao candidata
    tambem avalia a insercao do bloco INVERTIDO quando seguro (ver prova de
    correcao no docstring do modulo). tamanho_bloco=1 nao tem orientacao
    (bloco de 1 elemento) -- funciona mas degenera pro or-opt comum."""
    t0 = time.time()
    if raiz is None:
        raiz = ordem_grupos[0]
    ordem = _rotacionar(ordem_grupos, raiz)
    n = len(ordem)
    k = tamanho_bloco
    if n < k + 3:
        return ordem, False
    preds_de, succs_de = _preds_succs(pares)
    # pares internos possiveis: para checagem rapida por bloco, indexa os
    # pares como um set de tuplas (independente de ordem) pra teste O(k^2)
    # por bloco candidato (k e' pequeno, 2-3 -- barato).
    pares_set = set()
    for p, s in pares:
        pares_set.add((p, s))
        pares_set.add((s, p))

    def bloco_tem_par_interno(bloco):
        for a in range(len(bloco)):
            for b in range(a + 1, len(bloco)):
                if (bloco[a], bloco[b]) in pares_set:
                    return True
        return False

    def custo_interno_direcional(seq):
        # soma das arestas entre elementos CONSECUTIVOS de seq, na ordem dada
        # -- matriz assimetrica, NUNCA assumir que isso e' igual ao mesmo
        # bloco em outra direcao (ver docstring do modulo).
        total = 0.0
        for t in range(len(seq) - 1):
            d = _dist(matrix, cidade_de[seq[t]], cidade_de[seq[t + 1]])
            if d == INF:
                return INF
            total += d
        return total

    melhorou_algo = False
    melhorou_nesta_passada = True
    while melhorou_nesta_passada and time.time() - t0 < time_limit:
        melhorou_nesta_passada = False
        for i in range(1, n - k + 1):
            if time.time() - t0 > time_limit:
                break
            bloco = ordem[i:i + k]
            if raiz in bloco:
                continue
            a = ordem[i - 1]
            b = ordem[(i + k) % n]
            if a in bloco or b in bloco:
                continue

            pode_inverter = (k >= 2) and not bloco_tem_par_interno(bloco)
            bloco_inv = bloco[::-1] if pode_inverter else None
            # matriz assimetrica: o custo INTERNO do bloco muda de direcao
            # quando invertido -- MESMO pra k=2 (1 aresta so': d(g0,g1) na
            # orientacao original vs. d(g1,g0) na invertida, valores
            # DIFERENTES sob matriz assimetrica) -- recomputado
            # explicitamente pras 2 direcoes, nunca assumido invariante
            # (bug encontrado em autoverificacao, ver docstring do modulo).
            delta_interno_inv = 0.0
            if pode_inverter:
                c_int_fwd = custo_interno_direcional(bloco)
                c_int_inv = custo_interno_direcional(bloco_inv)
                if c_int_fwd == INF or c_int_inv == INF:
                    pode_inverter = False
                else:
                    delta_interno_inv = c_int_inv - c_int_fwd

            d_a_g0 = _dist(matrix, cidade_de[a], cidade_de[bloco[0]])
            d_gk_b = _dist(matrix, cidade_de[bloco[-1]], cidade_de[b])
            d_a_b = _dist(matrix, cidade_de[a], cidade_de[b])
            if d_a_b == INF:
                continue
            custo_remove = d_a_g0 + d_gk_b - d_a_b

            sem_bloco = ordem[:i] + ordem[i + k:]
            pos_sem_bloco = {grp: idx for idx, grp in enumerate(sem_bloco)}
            L = max((pos_sem_bloco[p] for g in bloco for p in preds_de.get(g, ())
                     if p in pos_sem_bloco), default=-1)
            R = min((pos_sem_bloco[s] for g in bloco for s in succs_de.get(g, ())
                     if s in pos_sem_bloco), default=len(sem_bloco))
            j_min, j_max = max(0, L), min(len(sem_bloco) - 1, R - 1)
            if j_min > j_max:
                continue

            melhor_delta, melhor_pos = 0.0, None
            for j in range(j_min, j_max + 1):
                c = sem_bloco[j]
                d = sem_bloco[(j + 1) % len(sem_bloco)]
                if c in bloco or d in bloco:
                    continue
                d_c_d = _dist(matrix, cidade_de[c], cidade_de[d])

                # orientacao original
                d_c_g0 = _dist(matrix, cidade_de[c], cidade_de[bloco[0]])
                d_gk_d = _dist(matrix, cidade_de[bloco[-1]], cidade_de[d])
                if d_c_g0 != INF and d_gk_d != INF:
                    custo_insere = d_c_g0 + d_gk_d - d_c_d
                    delta = custo_insere - custo_remove
                    if delta < melhor_delta - 1e-9:
                        melhor_delta = delta
                        melhor_pos = sem_bloco[:j + 1] + bloco + sem_bloco[j + 1:]

                # orientacao invertida (so' se segura pra este bloco)
                if pode_inverter:
                    d_c_gk = _dist(matrix, cidade_de[c], cidade_de[bloco_inv[0]])
                    d_g0_d = _dist(matrix, cidade_de[bloco_inv[-1]], cidade_de[d])
                    if d_c_gk != INF and d_g0_d != INF:
                        custo_insere_inv = d_c_gk + d_g0_d - d_c_d
                        delta_inv = custo_insere_inv - custo_remove + delta_interno_inv
                        if delta_inv < melhor_delta - 1e-9:
                            melhor_delta = delta_inv
                            melhor_pos = sem_bloco[:j + 1] + bloco_inv + sem_bloco[j + 1:]

            if melhor_pos is not None:
                ordem = melhor_pos
                melhorou_algo = True
                melhorou_nesta_passada = True
                # sem break -- mesma varredura completa ja verificada do
                # or-opt de bloco comum (Secao 90).
    return ordem, melhorou_algo
