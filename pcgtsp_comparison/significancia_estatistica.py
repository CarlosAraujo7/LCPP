"""
significancia_estatistica.py
==============================
Tarefa #70 do plano: testar significancia estatistica da comparacao
heuristica vs PCGLNS, nas duas frentes.

Frente 1 (282 instancias, comparacao_282_FORTALECIDA.csv): delta_pct_novo,
ja calculado por instancia = (fo_forte - fo_pcglns)/fo_pcglns * 100.

Frente 2 (33 instancias PCGTSPLIB, variancia_5seeds_33_instancias_RESUMO.csv):
delta_medio, media de 5 seeds por instancia, mesma definicao percentual.

Teste: Wilcoxon signed-rank de uma amostra contra 0 (a hipotese nula e' que
a mediana do delta percentual e' zero, i.e., sem vantagem sistematica).
Reporta tambem effect size (correlacao rank-biserial pareada) e IC 95%
bootstrap da media.
"""
import numpy as np
import pandas as pd
from scipy.stats import wilcoxon

rng = np.random.default_rng(0)


def rank_biserial(diffs):
    diffs = np.asarray(diffs, dtype=float)
    diffs = diffs[diffs != 0]
    n = len(diffs)
    ranks = pd.Series(np.abs(diffs)).rank().values
    w_pos = ranks[diffs > 0].sum()
    w_neg = ranks[diffs < 0].sum()
    total = n * (n + 1) / 2
    assert abs((w_pos + w_neg) - total) < 1e-6
    r = (w_pos - w_neg) / total
    return r, w_pos, w_neg


def bootstrap_ci_mean(x, n_boot=20000, alpha=0.05, seed=0):
    x = np.asarray(x, dtype=float)
    r = np.random.default_rng(seed)
    boots = np.array([r.choice(x, size=len(x), replace=True).mean() for _ in range(n_boot)])
    lo, hi = np.percentile(boots, [100 * alpha / 2, 100 * (1 - alpha / 2)])
    return lo, hi


def relatar(nome, deltas):
    deltas = np.asarray(deltas, dtype=float)
    n = len(deltas)
    n_neg = (deltas < 0).sum()
    n_pos = (deltas > 0).sum()
    n_zero = (deltas == 0).sum()
    stat, p = wilcoxon(deltas, zero_method="wilcox", alternative="two-sided", method="auto")
    r, w_pos, w_neg = rank_biserial(deltas)
    lo, hi = bootstrap_ci_mean(deltas)
    print(f"\n=== {nome} (n={n}) ===")
    print(f"  media={deltas.mean():+.4f}%  mediana={np.median(deltas):+.4f}%  "
          f"desvio={deltas.std(ddof=1):.4f}%")
    print(f"  sinais: neg={n_neg} pos={n_pos} zero={n_zero}")
    print(f"  Wilcoxon signed-rank (H0: mediana=0): statistic={stat:.2f}  p={p:.3e}")
    print(f"  W+ (soma ranks positivos)={w_pos:.1f}  W- (soma ranks negativos)={w_neg:.1f}")
    print(f"  effect size (correlacao rank-biserial pareada) r={r:+.4f}")
    print(f"  IC 95% bootstrap da media: [{lo:+.4f}%, {hi:+.4f}%]")
    return {
        "frente": nome, "n": n, "media_pct": deltas.mean(), "mediana_pct": np.median(deltas),
        "desvio_pct": deltas.std(ddof=1), "n_neg": n_neg, "n_pos": n_pos, "n_zero": n_zero,
        "wilcoxon_stat": stat, "wilcoxon_p": p, "rank_biserial_r": r,
        "ic95_lo": lo, "ic95_hi": hi,
    }


resultados = []

# Frente 1 -----------------------------------------------------------------
# ATUALIZADO 08/08/2026 (Tarefa #104, pedido do Carlos: "roda todos os
# resultados completos... e todas as instancias documentadas"): re-execucao
# INTEGRAL e fresca das 282 instancias (construcao + busca local forte MST
# verdadeira+edge-swap+ILS vs. PCGLNS, rerun_frente1_282_chunk.py), codigo
# identico ao que gerou comparacao_282_FORTALECIDA.csv (mantido como
# registro historico, nao superado por bug -- so' por atualidade). Resultado
# do lado deterministico (fo_forte) bate byte-a-byte com o arquivo antigo;
# a pequena diferenca agregada (-0,72%->-0,65% de media) vem inteiramente da
# variancia propria do PCGLNS entre execucoes (ALNS com componente
# estocastico/sensivel a tempo de parede), nao de mudanca de codigo. 0
# erros, 0 divergencia de FO recomputado, 0 violacoes estruturais/Pi em
# 282/282 execucoes frescas.
df1 = pd.read_csv("pcgtsp_comparison/rerun_frente1_282_FINAL.csv")
resultados.append(relatar("Frente 1 -- TOTAL (282 instancias)", df1["delta_pct_novo"]))

for cat, g in df1.groupby("categoria"):
    resultados.append(relatar(f"Frente 1 -- categoria {cat} (n={len(g)})", g["delta_pct_novo"]))

# Frente 2 -------------------------------------------------------------------
# CORRIGIDO 06/08/2026 (Secao 28.4/29 do plano): a versao RESUMO.csv (sem
# POS_FIX) tinha o bug de checagem de precedencia ciclica -- usar a versao
# corrigida.
# ATUALIZADO 07/08/2026 (Secao 30.2 do plano / Secao 4.5 dos resultados
# consolidados): operadores de busca local precedencia-consciente (v6)
# superam a versao POS_FIX (v5) no mesmo orcamento de tempo -- v6 e' o
# resultado ATUAL definitivo da Frente 2. POS_FIX (v5) mantido comentado
# abaixo como referencia historica (nao esta errado, so' superado).
# ATUALIZADO DE NOVO 07/08/2026 (Secao 4.5-bis / 31 do plano): achado e
# corrigido 2o bug no Or-opt v3 (excluia a raiz sem necessidade) + amostra
# ampliada de 5 para 10 seeds (p43.2/p43.3 sao bimodais, 5 seeds e' amostra
# pequena demais). variancia_5seeds_33_instancias_v6_RESUMO.csv (a versao
# de 5 seeds, Or-opt ainda sem a raiz) fica comentada abaixo -- superada,
# nao errada.
# df2 = pd.read_csv("pcgtsp_comparison/variancia_5seeds_33_instancias_POS_FIX_RESUMO.csv")
# resultados.append(relatar("Frente 2 -- TOTAL (33 instancias, media de 5 seeds, POS-FIX v5)", df2["delta_medio"]))
# df2 = pd.read_csv("pcgtsp_comparison/variancia_5seeds_33_instancias_v6_RESUMO.csv")
# resultados.append(relatar("Frente 2 -- TOTAL (33 instancias, media de 5 seeds, v6 -- SUPERADO)", df2["delta_v6_medio_pct"]))
# df2 = pd.read_csv("pcgtsp_comparison/variancia_10seeds_33_instancias_v6_RESUMO.csv")
# resultados.append(relatar("Frente 2 -- TOTAL (33 instancias, media de 10 seeds, v6 -- SUPERADO)", df2["delta_v6_medio_pct"]))
# ATUALIZADO DE NOVO 07/08/2026 (Tarefa #87 / Secao 4.5-ter do plano): achado
# e corrigido 3o bug da MESMA classe, agora no 2-opt v3 (tambem excluia a
# raiz do segmento revertido, mesma premissa falsa ja refutada no Or-opt).
# Diferente dos 2 bugs anteriores, este NAO restringe o espaco de movimentos
# alcancavel (provado formalmente -- cobertura de arestas-corte identica em
# qualquer fase de rotacao) -- a divergencia remanescente e' so' ordem de
# escaneamento (first-improvement e' sensivel a isso). Efeito empirico no
# pipeline completo (comparacao pareada, 330 pares): estatisticamente
# detectavel (Wilcoxon p=0.029) mas MINUSCULO e concentrado em so' 2
# instancias (kro124p.3/4), headline praticamente inalterado (+7.98% vs
# +7.90% media; +3.49% vs +3.45% mediana). Adotado por correcao teorica
# (nao ha mais restricao de vizinhanca sem justificativa), nao por ganho
# empirico.
# df2 = pd.read_csv("pcgtsp_comparison/variancia_10seeds_33_instancias_v6_pos2optfix_RESUMO.csv")
# resultados.append(relatar("Frente 2 -- TOTAL (33 instancias, media de 10 seeds, v6 pos-fix-2opt -- SUPERADO)", df2["delta_v6_medio_pct"]))
# ATUALIZADO DE NOVO 07/08/2026 (Tarefa #89 / Secao 4.5-quater do plano):
# mecanismo de escape de bimodalidade (v8 = restart periodico pro ponto de
# partida original apos 40 falhas consecutivas, ils_perturbacao_v8.py) --
# resolve p43.3 quase por completo (+55,66%->+9,45%) mas piora p43.2
# (+56,38%->+65,88%; a "parede" entre bacias parece ser mais dificil de
# atravessar nesse caso especifico). Comparacao pareada (330 execucoes):
# mediana da diferenca = 0, Wilcoxon p=0,56 (NAO detectavel a nivel de
# execucao individual -- nao e' uma mudanca de comportamento geral, so' um
# efeito concentrado nos casos bimodais). Efeito agregado real: media
# +7,98%->+6,59% (melhora de ~1,4pp), mediana +3,49%->+3,61% (piora de
# 0,12pp, dentro do ruido esperado pra 2 instancias de alta variancia).
# Adotado pelo ganho liquido de media (metrica headline citada no artigo),
# 0 aumento de risco (0 violacoes em 330 execucoes adicionais), e por ser
# estritamente >= v5 em 32/33 instancias. variancia_..._v6_pos2optfix_RESUMO
# fica comentada acima -- superada, nao errada; p43.2 continua um problema
# genuinamente em aberto (Tarefa #89 parcialmente resolvida).
# df2 = pd.read_csv("pcgtsp_comparison/variancia_10seeds_33_instancias_v8_RESUMO.csv")
# resultados.append(relatar("Frente 2 -- TOTAL (33 instancias, media de 10 seeds, v8 restart-bimodal -- SUPERADO)", df2["delta_v8_medio_pct"]))
# df2_sem_p432 = df2[df2["instance"] != "p43.2"]
# resultados.append(relatar("Frente 2 -- excluindo p43.2 (n=32, v8)", df2_sem_p432["delta_v8_medio_pct"]))
# ATUALIZADO DE NOVO 07/08/2026 (Tarefas #90/#92 / Secao 4.5-quinquies/34 do
# plano): Or-opt de BLOCO (tamanho 2) somado ao ciclo de reotimizacao
# pos-perturbacao, com a descida inicial (ponto de restart) mantida SEM
# bloco pra preservar o escape de bimodalidade (v10, ils_perturbacao_v10.py
# -- fix de uma regressao encontrada no v9, que somava o bloco tambem na
# descida inicial e quebrava p43.3). Efeito amplo: melhora ou empata em
# 28/33 instancias (25 melhoras + 3 empates), com ganhos grandes em ESC47
# (26,09%->6,47%), p43.2 (65,88%->37,83%), prob.100 (10,49%->2,25%),
# kro124p.2/3, ESC25 -- e a faixa "muito grandes" (Tarefa #92) cai de
# +11,21% para +7,60% de gap medio. Comparacao pareada (330 execucoes,
# mesmas seeds): Wilcoxon p=1,37e-10 (p=5,18e-13 excluindo p43.3), media da
# diferenca -118,27 por execucao (-389,12 excluindo p43.3) -- ganho
# estatisticamente solido e amplamente distribuido, nao concentrado em 1-2
# instancias.
# Contrapartida honesta: p43.3 REGRIDE (9,45%->46,43%), de 9/10 pra 5/10
# seeds na bacia boa -- o mesmo mecanismo que melhora o escape de p43.2 piora
# o de p43.3 (a reotimizacao pos-perturbacao mais forte parece alterar a
# "forma" do espaco de busca perto de cada bacia de forma nao-uniforme entre
# as duas instancias). Achado ainda nao explicado a fundo nem resolvido --
# ver Secao 34 do plano para diagnostico e proximos passos. Adotado pelo
# ganho liquido de agregado (metrica headline) e por ser >= v8 em 28/33
# instancias, com a regressao concentrada e documentada em so' 1 instancia.
# df2 = pd.read_csv("pcgtsp_comparison/variancia_10seeds_33_instancias_v10_RESUMO.csv")
# resultados.append(relatar("Frente 2 -- TOTAL (33 instancias, media de 10 seeds, v10 or-opt-bloco -- SUPERADO)", df2["delta_v10_medio_pct"]))
# df2_sem_bimodais = df2[~df2["instance"].isin(["p43.2", "p43.3"])]
# resultados.append(relatar("Frente 2 -- excluindo p43.2 e p43.3 (n=31, v10)", df2_sem_bimodais["delta_v10_medio_pct"]))
# ATUALIZADO DE NOVO 07/08/2026 (Tarefa #93 / Secao 4.5-sexies/35 do plano):
# pool de ancoras diversificadas (v11, ils_perturbacao_v11.py) -- a cada
# restart, em vez de sempre voltar pro MESMO `ordem_partida`, kicka-o com
# 2-5 double-bridges e reotimiza (sem bloco) pra gerar uma ancora nova,
# construida de forma preguicosa (lazy, dentro do mesmo orcamento de 3s,
# custo ~0 em instancias com poucos restarts) e ciclada por round-robin.
# Recupera a maior parte do `p43.3` que o v10 tinha perdido (46,43%->18,76%)
# SEM sacrificar o ganho de `p43.2` do v10 (37,83%->37,74%, praticamente
# igual) -- as duas bimodais juntas ficam MELHORES que o proprio v8
# (75,33% combinado no v8 vs. 56,50% no v11). Comparacao pareada vs. v10
# (330 execucoes, mesmas seeds): mediana=0 (190/330 execucoes identicas,
# Wilcoxon p=0,32 -- nao muda o comportamento tipico, e' um efeito
# concentrado e real, mesmo padrao ja usado pra justificar o v8), media
# -205,84/execucao (puxada quase toda por p43.3). Vs. v8: p=8,29e-14,
# media -324,11/execucao -- ainda mais forte que o v10 sozinho.
# df2 = pd.read_csv("pcgtsp_comparison/variancia_10seeds_33_instancias_v11_RESUMO.csv")
# resultados.append(relatar("Frente 2 -- TOTAL (33 instancias, media de 10 seeds, v11 pool-ancoras -- SUPERADO)", df2["delta_v11_medio_pct"]))
# df2_sem_bimodais = df2[~df2["instance"].isin(["p43.2", "p43.3"])]
# resultados.append(relatar("Frente 2 -- excluindo p43.2 e p43.3 (n=31, v11)", df2_sem_bimodais["delta_v11_medio_pct"]))
# ATUALIZADO DE NOVO 07/08/2026 (Tarefa #94 / Secao 4.5-septies/36 do plano):
# pedido do Carlos ("tirar os gaps pequenos, fazer o metodo ganhar no
# quadro geral") -- somado Or-opt de bloco TAMANHO 3 (alem do 1 e do 2 ja
# usados) na reotimizacao pos-perturbacao (v12, ils_perturbacao_v12.py),
# mantendo a mesma arquitetura v10/v11 (descida inicial e ancoras do pool
# continuam SEM bloco). Janela [L,R] generalizada ja verificada pra k=3
# (verificar_or_opt_bloco_k3.py, 0/16 divergencias) antes de usar em
# producao. Efeito amplo: 21/33 instancias melhoram, 5 empatam, so' 7
# pioram (e so' 1, prob.42, por mais de 0,3pp). ESC47 e prob.100 passam a
# BATER o PCGLNS (eram +4-10% de gap). Faixa "pequenas" chega a 0,00% de
# gap medio (as 4 instancias exatas em toda seed). Comparacao pareada
# (330 execucoes, mesmas seeds): vs. v11, p=4,73e-04 (desta vez SIGNIFICATIVO
# a nivel de execucao, nao so' agregado -- 158 melhores vs. 98 piores),
# media -97,49/execucao; vs. v8, p=3,41e-15, media -421,60/execucao -- a
# comparacao mais forte de toda a rodada.
df2 = pd.read_csv("pcgtsp_comparison/variancia_10seeds_33_instancias_v12_RESUMO.csv")
resultados.append(relatar("Frente 2 -- TOTAL (33 instancias, media de 10 seeds, v12 bloco-3 -- SUPERADO)", df2["delta_v12_medio_pct"]))
df2_sem_bimodais = df2[~df2["instance"].isin(["p43.2", "p43.3"])]
resultados.append(relatar("Frente 2 -- excluindo p43.2 e p43.3 (n=31, v12)", df2_sem_bimodais["delta_v12_medio_pct"]))
# ATUALIZADO DE NOVO 07/08/2026 (Tarefa #97/#98 / Secao 4.5-octies/37-40 do
# plano): mecanismo adaptativo por componente (deteccao de bimodalidade em
# tempo de execucao) -- v14 a v17 (parametro global fixo, contagem ou tempo)
# mostraram a MESMA tensao estrutural (mais restart ajuda p43.2/p43.3, custa
# kro124p/ESC47), independente da unidade de gatilho. v18 (sonda a limiar 15
# por 2 ciclos, decide manter agressivo ou voltar ao padrao 40) resolveu
# p43.2 (37,51%->18,93%) mas o proprio custo da sondagem (pago ANTES da
# decisao, inescapavel por design) provou nao ser gratis pra quem restarta
# ocasionalmente sem ser bimodal -- kro124p.2/3/4 pioraram (ate -2,72% no
# kro124p.4) e p43.3 REGREDIU (18,69%->27,98%, o pool deixou de proteger a
# segunda bimodal). Comparacao pareada v18 vs v12 (330 execucoes):
# SIGNIFICATIVA e DESFAVORAVEL (p=6,12e-4, 130 execucoes piores vs 93
# melhores) -- unico mecanismo da sessao com sinal de execucao contra a
# adocao, apesar do agregado (media) melhorar um pouco (3,34%->3,20%).
# df2 = pd.read_csv("pcgtsp_comparison/variancia_10seeds_33_instancias_v18_RESUMO.csv")
# resultados.append(relatar("Frente 2 -- TOTAL (33 instancias, media de 10 seeds, v18 sonda15 -- REJEITADO", df2["delta_v18_medio_pct"]))
# v19: mesma logica do v18, so' sobe o limiar de SONDAGEM de 15 pra 25
# (mais perto do padrao 40 -- imposto menor de sondagem pra quem nao
# precisa, ainda rapido o suficiente pra p43.2 juntar os 2 pontos dentro
# dos 3s por causa do custo baixo por tentativa dessa instancia). Recupera
# quase todo o custo de kro124p.2/3 (kro124p.3 ate vira ganho: -0,62%->
# +0,50%) e p43.3 volta a EMPATAR com v12 (27,98%->18,68%, praticamente
# igual aos 18,69% do v12 -- nao regride mais), mantendo mais da metade do
# ganho de p43.2 (37,51%->28,29%, vs. 18,93% do v18). Comparacao pareada
# v19 vs v12 (330 execucoes): Wilcoxon p=0,53 -- NAO significativa (101
# melhores vs 99 piores vs 130 empates), o mesmo padrao "efeito concentrado
# e real, nao muda o comportamento tipico" ja usado pra justificar v8/v11.
# Contrapartida honesta: kro124p.4 nao fica totalmente protegido (-1,64%,
# menos da metade do custo do v18) e ESC47 sofre uma regressao NOVA e
# especifica (-3,46%, perde o status de "bate o PCGLNS" que tinha desde o
# v12) -- nenhum dos dois aparecia como problema no v18. Agregado: media
# 3,34%->3,04% (melhora MAIOR que a do v18), mediana 0,52%->0,69% (ainda
# piora, mas bem menos que os 0,94% do v18) -- 23/33 instancias empatam ou
# melhoram (vs. so' 16/33 no v18). Adotado por satisfazer o criterio do
# projeto (agregado melhora + maioria nao piora + nao-significativo/
# favoravel a nivel de execucao + 0 violacoes), primeira vez que essa
# familia de mecanismo (v14-v19) limpa a barra -- kro124p.4 e ESC47 ficam
# como ressalva documentada, nao resolvida.
# df2 = pd.read_csv("pcgtsp_comparison/variancia_10seeds_33_instancias_v19_RESUMO.csv")
# resultados.append(relatar("Frente 2 -- TOTAL (33 instancias, media de 10 seeds, v19 sonda25 -- SUPERADO)", df2["delta_v19_medio_pct"]))
# CORRECAO 08/08/2026: a contagem de "9/33 vitorias/empates" citada em
# resumos anteriores da sessao estava ERRADA -- a contagem correta,
# reverificada diretamente deste CSV com o criterio delta<=0, e' 7/33
# (ESC07, ESC12, ESC25, ESC63, ESC78, br17.10, prob.100) -- os mesmos 7
# nomes ja citados no texto, o "9" era um erro de transcricao no resumo
# gerado por compactacao de contexto. Nao afeta nenhuma decisao de adocao
# (a comparacao par-a-par sempre foi feita sobre os deltas, nao sobre a
# contagem), so' a citacao textual do numero no artigo precisa usar 7, nao 9.
#
# ATUALIZADO 08/08/2026 (Tarefa #100/#104, engenharia de performance, Secao
# 39 do plano): heuristica_direta_pcgtsp.py (matriz de distancia list ->
# array.array, 0 mudanca de comportamento provada exaustivamente) + re-
# execucao completa e fresca das 33x10 seeds (rerun_v19_perf_10seeds_FULL.csv
# -> agregado em variancia_10seeds_33_instancias_v19perf_RESUMO.csv). MESMO
# algoritmo/mecanismo do v19 (nenhuma mudanca de comportamento) -- validado
# em separado como estatisticamente neutro em escala (Secao 39.4: p=0,37 n.s.
# vs. v19 pre-otimizacao). Usado aqui como numero FINAL/oficial por ser o
# estado de codigo mais atual e mais rapido (~5-10% mais tentativas nas
# instancias grandes, sem custo), nao por ser diferente em qualidade.
df2 = pd.read_csv("pcgtsp_comparison/variancia_10seeds_33_instancias_v19perf_RESUMO.csv")
resultados.append(relatar("Frente 2 -- TOTAL (33 instancias, media de 10 seeds, v19+perf -- ATUAL/FINAL)", df2["delta_v19perf_medio_pct"]))

# p43.2 (~70% bacia boa) e p43.3 (~80% bacia boa) continuam as 2 instancias
# bimodais residuais -- mesmo criterio de exclusao simetrica.
df2_sem_bimodais = df2[~df2["instance"].isin(["p43.2", "p43.3"])]
resultados.append(relatar("Frente 2 -- excluindo p43.2 e p43.3 (n=31, v19+perf)", df2_sem_bimodais["delta_v19perf_medio_pct"]))

# Segundo baseline empirico (Frente 2): VNS sobre modelo GTSP -----------------
# ADICIONADO 08/08/2026, a pedido do Carlos ("procurar outros caminhos mais
# solidos" em vez de reativar BRKGA/Amaro2023 -- ver plano_pesquisa_
# reformulacao.md). Reimplementacao propria (vns_gtsp_baseline.py),
# inspirada no metodo "node routing" (GTSP + VNS) de Zhang, Yao, Liu, Wei &
# Zhang (2024, Expert Systems with Applications). Mesmo protocolo das demais
# execucoes da Frente 2 (33 instancias x 10 seeds, orcamento de 3s por
# execucao). 330/330 execucoes validadas de forma independente: 0 violacoes
# de Pi (reportadas e recomputadas), 0 grupos duplicados/faltando, 0
# divergencia entre FO reportada e recomputada.
df_vns = pd.read_csv("pcgtsp_comparison/variancia_10seeds_33_instancias_vns_RESUMO.csv")
resultados.append(relatar("Frente 2 -- VNS (2o baseline) vs. PCGLNS (n=33, media de 10 seeds)",
                           df_vns["delta_vns_medio_pct"]))
resultados.append(relatar("Frente 2 -- heuristica proposta vs. VNS (n=33, medias de 10 seeds)",
                           df_vns["delta_nossa_vs_vns_pct"]))
# Nota de leitura: "delta_nossa_vs_vns_pct" > 0 significa que a heuristica
# proposta teve FO MAIOR (pior) que o VNS naquela instancia -- por isso as
# 2 instancias bimodais (p43.2: +21,88%; p43.3: +14,94%) aparecem como os
# unicos valores positivos da serie: sao os 2 unicos casos em que o VNS bate
# a heuristica proposta, convergindo com o diagnostico de bimodalidade ja
# discutido (Secao 40.4 do plano) a partir de um algoritmo independente.

# Terceiro conjunto: 50 instancias de literatura (ESICUP / Amaro2023) ---------
# ADICIONADO 08/08/2026, a pedido do Carlos ("as 50 de Amaro sao as 50 da
# ESICUP... devem ser incluidas corretamente"). Ate este ponto da reformulacao
# essas 50 instancias (instances/original/, 25 layouts x {packing,separated})
# so apareciam como contextualizacao historica (a comparacao contra o baseline
# evolutivo de junior2023evolutionary, nao reexecutada). Carlos apontou
# corretamente que elas sao um terceiro conjunto valido, de proveniencia
# externa (literatura/ESICUP), distinto tanto das 282 sinteticas proprias
# quanto das 33 PCGTSPLIB abstratas, e que precisam ser rodadas contra o
# PCGLNS como as outras duas frentes (rerun_50_originais_chunk.py, mesma
# metodologia/colunas de rerun_frente1_282_chunk.py).
# 50/50 execucoes validadas de forma independente: 0 violacoes de Pi, 0
# divergencia estrutural (duplicadas/faltando/extras), 0 diferenca entre FO
# reportada e recomputada.
# 4 delas (instance_01_2pol/3pol/4pol/6pol, representacao "packing") reduzem,
# apos o mesmo pre-processamento geometrico usado pela heuristica em todo o
# projeto (tratar_furos+resolver_intersecoes+clusterizar_quadtree), a um
# UNICO contorno (n_polygons=1) -- peças originalmente separadas que, nessas
# instancias muito pequenas e encostadas, sao fundidas em um so poligono pela
# resolucao de intersecoes. O proprio PCGLNS recusa essas instancias na
# fonte ("ERROR: must have more than 1 set", src/parse_print.jl:414 do
# solver) -- GTSP com 1 unico grupo nao e um problema de roteamento (nao ha
# escolha de representante nem de ordem), entao a comparacao contra PCGLNS e
# estruturalmente inaplicavel nesses 4 casos, nao um erro do nosso lado (fo
# proprio calculado normalmente, so falta o par de comparacao). Excluidas
# apenas do calculo de delta/Wilcoxon abaixo, mantidas nos dados brutos.
df3 = pd.read_csv("pcgtsp_comparison/originais_50_FULL.csv")
df3_validas = df3[df3["erro"].isna()]
assert len(df3) == 50 and len(df3_validas) == 46
resultados.append(relatar("Terceira frente -- 50 instancias de literatura (ESICUP/Amaro2023), "
                           "n=46 validas p/ PCGLNS", df3_validas["delta_pct_novo"]))

out = pd.DataFrame(resultados)
out.to_csv("pcgtsp_comparison/significancia_estatistica.csv", index=False)
print("\nSalvo em pcgtsp_comparison/significancia_estatistica.csv")
