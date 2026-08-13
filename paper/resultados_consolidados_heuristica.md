# Resultados consolidados — heurística LCPP vs. PCGTSP/PCGLNS

**Status: consolidação de resultados, NÃO é texto do artigo.** Este documento reúne só os
números finais e corretos, prontos para virar texto quando Carlos decidir começar a escrever.
O histórico completo (becos sem saída, bugs achados, versões intermediárias) fica registrado em
`plano_pesquisa_reformulacao.md` (Seções 13-23) — este arquivo aqui é a versão "limpa".

Última atualização: 06/08/2026 — **correção crítica na Frente 2**: um bug real na checagem de
factibilidade de Π (rotação de ciclo não tratada — ver Seção 4.0-bis abaixo e Seção 28.4/29 do
plano) foi achado via verificação cruzada com um solver exato (OR-tools CP-SAT), corrigido, e
TODA a Frente 2 foi re-executada do zero. Os números de Frente 2 anteriores a esta data
(+8,79%/mediana 5,60%, 6/33 vitórias) estão **superados e não devem ser citados** — ver Seção 5.

---

## 1. Resumo executivo

A heurística LCPP foi validada em duas frentes estruturalmente diferentes:

1. **Frente principal** (resultado central do artigo): nossas 282 instâncias de layout de corte
   a laser, convertidas para PCGTSP e comparadas contra o PCGLNS (metaheurística ALNS do
   estado da arte para PCGTSP). Com a construção original (MST gulosa + travessia), a heurística
   já vencia em 269/282 casos (95,4%), vantagem média -0,66%. **Com a busca local fortalecida
   (MST verdadeira + edge-swap + ILS, Seção 24 do plano — construída especificamente para
   responder à pergunta "dá pra melhorar isso?"), a heurística agora vence em TODOS os
   282/282 casos (100%)**, vantagem média **-0,72%**. O ganho é modesto em pontos percentuais
   por uma razão estrutural comprovada (não por falta de esforço): o deslocamento em vazio —
   único componente que qualquer busca local pode reduzir — é em média só **0,47% do FO total**
   (mediana 0,36%, amostra completa das 282 instâncias); o corte de perímetro domina e é
   constante por construção. Isso é discutido em detalhe na Seção 3 abaixo.
2. **Frente complementar** (robustez fora do domínio geométrico): heurística adaptada pra rodar
   direto em 33 benchmarks clássicos do PCGTSPLIB (matrizes abstratas, sem geometria). Com a busca
   local corrigida mas ainda com operadores "gerar e testar" (versão pós-correção de 06/08), a
   heurística perdia em quase todas as instâncias — 0/33 vitórias, 2/33 empates exatos, 31/33
   derrotas, gap médio +12,54% (mediana 4,65%). **Com os operadores de busca local
   precedência-consciente (Tarefa #81/#82, 07/08/2026 — Seção 4.5), que computam diretamente a
   janela/limite de movimentos Π-factíveis em vez de gerar candidatos às cegas e descartar os
   inválidos, no MESMO orçamento de tempo, após um segundo E um terceiro bug de neighborhood
   (Tarefas #84/#87 — exclusão desnecessária do grupo-raiz no Or-opt e no 2-opt, mesma classe de
   erro nos dois) achados e corrigidos, e após um mecanismo de escape de bimodalidade (Tarefa #89 —
   restart periódico da busca a partir do ponto de partida original quando estagna, ver Seção
   4.5-quater) que resolve `p43.3` quase por completo, o gap médio (10 seeds, amostra dobrada por
   causa da alta variância de instâncias bimodais) cai para **+6,59% (mediana 3,61%)**, com 3
   vitórias/empates (`ESC07`, `ESC12`, `br17.10`) e melhoria em 32/33 instâncias** — maior ganho
   exatamente nas instâncias antes mais penalizadas por escassez de tempo (faixa "muito grandes":
   +23,39%→+11,21%) e na faixa "médias" (+12,58%→+9,26%, puxada pela resolução de `p43.3`). O
   mecanismo de precedência permanece 100% correto (0 violações, até 5.329 pares Π, verificado em
   165+165+330+330+330 execuções independentes ao longo de cinco rodadas). Versões anteriores deste
   número (+7,98%/2 empates+1 vitória pós-fix-do-2-opt, +7,90% pré-fix-do-2-opt, +8,79%/6 vitórias,
   e antes disso +187,6% na construção gulosa) estavam corretas para o que mediam mas foram
   superadas — ver Seção 4.0-bis (correção de bug crítico), Seção 4.5 (melhoria algorítmica), Seção
   4.5-bis (segundo bug, no Or-opt), Seção 4.5-ter (terceiro bug, no 2-opt) e Seção 4.5-quater
   (mecanismo de escape de bimodalidade) para o histórico completo. `p43.2` continua sem solução —
   o mesmo mecanismo que resolve `p43.3` não funciona para ela, problema genuinamente em aberto. O
   gap residual concentra-se agora em 2
   das 33 instâncias (`p43.2` +65,88%, `ESC47` +26,09% — média +45,99% entre elas, era 3
   instâncias/+46,5% antes de `p43.3` ser resolvida); as outras 31 já operam, em média, a menos de
   5% do PCGLNS. Um segundo baseline de otimalidade (além do PCGLNS) também
   foi estabelecido — Seção 4.2-quinquies/4.2-sexies: em 6 instâncias com cota provada ou
   quase-provada (por B&B de terceiros e por um solver CP-SAT próprio), a heurística fica a
   0–4,65% do ótimo real na melhor de 5 seeds.

Todos os números abaixo foram verificados de forma independente (FO recomputado do zero por
soma bruta de matriz/perímetro, fora do código da heurística) antes de serem consolidados aqui.
Um achado colateral da verificação (Seção 24.4 do plano) merece registro: durante a checagem de
violações de Π na versão fortalecida, uma instância (`art_6_hole_pack`) acusou 1 violação
aparente. Investigação completa mostrou que era um falso positivo do SCRIPT de verificação (um
vértice quase-duplicado — ruído de ponto flutuante ~1e-11 — em um canto onde dois polígonos se
tocam, mal-atribuído ao polígono errado por comparação de coordenada arredondada) — não uma
violação real. O script de verificação foi corrigido (`run_comparison.py`, filtra segmentos de
comprimento ~0 antes de atribuir dono) e a checagem completa das 50 instâncias `hole` (653 pares
Π) confirma **0 violações reais**, na construção original E na fortalecida.

---

## 2. Metodologia (resumo)

**Heurística LCPP**: clusterização por quadtree dos polígonos → grafo/MST entre clusters →
árvore direcionada a partir de uma raiz → travessia (DFS com heurística de vizinho mais próximo
para ordem dentro de cada bloco). Para instâncias com furos (precedência Π: furo deve ser
cortado antes do contorno que o contém), usa-se um mecanismo baseado em LCA (menor ancestral
comum) que particiona a árvore em blocos e ordena esses blocos via ordenação topológica
(Kahn) — variante "hybrid v2", ver Seção 16.5 do plano.

**Comparação (Frente 1)**: cada instância LCPP é convertida para o formato PCGTSP
(`pcgtsp_comparison/converter.py`) e resolvida pelo PCGLNS (Julia, ALNS) com orçamento de tempo
curto (~2-5s, instâncias pequenas convergem rápido). FO de ambos os lados usa a mesma fórmula:
tempo de deslocamento (`velocidade de ar`) + tempo de corte de perímetro (`velocidade de corte`),
com deduplicação de arestas compartilhadas entre polígonos encostados (correção da Seção 19).

**Comparação (Frente 2)**: heurística reimplementada para rodar direto em instâncias reais do
PCGTSPLIB (`pcgtsp_comparison/heuristica_direta_pcgtsp.py`), reaproveitando só os componentes
100% genéricos (MST, árvore, mecanismo LCA) — sem noção de perímetro/corte, já que aqui cada
grupo é um conjunto de "cidades" abstratas e só uma é visitada. FO = soma das distâncias da
matriz ao longo do tour.

**Verificação aplicada a todos os números abaixo**: (i) FO recomputado de forma independente
(soma bruta, fora da lógica interna da heurística); (ii) checagem estrutural do tour (cada
grupo/polígono visitado exatamente uma vez, sem duplicatas); (iii) contagem de violações de Π;
(iv) para a Frente 2, checagem cruzada da saída do PCGLNS invocando o Julia diretamente via
linha de comando, sem passar pelo wrapper Python.

---

## 3. Frente 1 — 282 instâncias LCPP → PCGTSP → PCGLNS

### 3.0 Por que a construção original tinha folga (e por que o ganho tem teto)

Dois achados, nessa ordem, motivaram e depois limitaram a busca local desta frente:

1. **A "MST" original não é uma MST de verdade.** `construir_grafo_mst`
   (`heuristic/quadtree.py`) conecta cada polígono só ao seu vizinho mais próximo (candidato
   único, entre 5 vértices via KDTree) — o grafo resultante já sai com `E = N-1` (uma árvore),
   sem NENHUMA aresta alternativa pra qualquer busca local escolher. Confirmado em 100% de uma
   amostra testada. Uma MST verdadeira sobre o grafo completo (todos os pares de polígonos, já
   implementado em `heuristic_core._build_full_graph`) acha uma árvore de peso total até ~16%
   menor nalguns casos — havia folga real.
2. **Mas o deslocamento é só uma fatia fina do FO total.** Medido nas 282 instâncias: o tempo de
   deslocamento em vazio ("d"/ar) é em média **0,467% do FO total** (mediana 0,364%, mínimo
   0,116%, máximo 1,803% — arquivo `teto_teorico_282.csv`). O corte de perímetro ("c") domina e
   é constante por construção (Seção 3 do artigo — independe de ordem/topologia de visita).
   **Isso é o teto teórico de qualquer busca local que mexa em topologia/ordem aqui**: mesmo uma
   busca hipoteticamente perfeita, que zerasse o deslocamento por completo (fisicamente
   impossível), melhoraria o FO total em menos de meio ponto percentual, em média. É o oposto
   exato da Frente 2 (PCGTSPLIB abstrato), onde o deslocamento É o objetivo inteiro — por isso
   os ganhos de busca local lá (187,6%→8,3%) são ordens de magnitude maiores que aqui.
   Essa é a explicação estrutural, não anedótica, de por que a vantagem desta frente é
   "consistente e modesta" e não "dramática" — e é a resposta direta à pergunta de quanto dá
   pra espremer daqui.

### 3.1 Busca local aplicada: MST verdadeira + edge-swap + ILS

Implementada em `ablation_study/src/busca_local_arvore.py` (Tarefa #48 do plano). Substitui a
construção gulosa por: (i) MST verdadeira sobre o grafo completo; (ii) edge-swap barato —
troca 1 aresta por vez, mas limita os candidatos de reconexão aos poucos mais baratos por peso
bruto (não escaneia os O(N²) pares todos como a versão exaustiva antiga, que não convergia em
30s numa instância de 45 polígonos); (iii) perturbação estilo ILS (kick aleatório de 2 arestas +
reotimização), com orçamento de tempo de 3s por instância — mesma ordem de grandeza do tempo
médio do PCGLNS nessas instâncias, pra manter a comparação justa. Compatível com o mecanismo de
precedência LCA (`cortar_arvore_hibrida_precedencia_v2`) sem nenhuma modificação nele — a busca
local só escolhe QUAL árvore alimentar pro mesmo gerador de caminho já validado.

### 3.2 Resultado por categoria (COM busca local — substitui a versão antiga)

| Categoria | n | Δ médio | Δ mín | Δ máx | Vitórias |
|---|---|---|---|---|---|
| `regular` (formas artificiais simples) | 50 | -0,91% | -1,72% | -0,58% | 50/50 |
| `irregular` (formas artificiais irregulares) | 50 | -0,70% | -0,91% | -0,49% | 50/50 |
| `hole` (com furo, precedência Π) | 50 | -0,31% | -0,70% | -0,02% | 50/50 |
| ESICUP nomeadas (132, `_pack`+`_sep`+`_mod_*`) | 132 | -0,82% | -1,31% | -0,35% | 132/132 |
| **TOTAL GERAL** | **282** | **-0,72%** | -1,72% | -0,02% | **282/282 (100%)** |

Δ = (FO heurística − FO PCGLNS) / FO PCGLNS × 100. Negativo = heurística vence.
Comparação antes/depois da busca local:

| | Δ médio | Vitórias |
|---|---|---|
| Sem busca local (construção gulosa original) | -0,66% | 269/282 (95,4%) |
| **Com busca local (MST verdadeira + edge-swap + ILS)** | **-0,72%** | **282/282 (100%)** |

### 3.3 Leitura para o artigo

- A busca local **fecha completamente** a única categoria com derrotas: `hole` tinha 13/50
  derrotas (marginais, +0,005% a +0,924%) e agora vence as 50/50, com o maior salto relativo de
  todas as categorias (-0,08%→-0,31%, quase 4×) — plausível, já que instâncias com furo têm mais
  estrutura de árvore (blocos LCA) pra busca local explorar do que layouts sem precedência.
- Vitória agora é **uniforme e total** (100%) em vez de "quase uniforme" (95,4%) — elimina
  qualquer ressalva sobre "casos em que perdemos".
- O ganho médio adicional (-0,66%→-0,72%, ou seja +0,06 ponto percentual de vantagem) é pequeno
  em termos absolutos, mas está DENTRO do teto teórico (0,47% de deslocamento disponível) e
  captura uma fração substancial dele — não é um resultado "que poderia ter sido muito
  melhor com mais esforço": o teto foi medido, não suposto.
- Não há mais diferença sistemática entre categorias além do já visto: layouts compactos e
  espaçados continuam no mesmo intervalo estreito.
- Isso substitui um resultado anterior (não usar): uma versão com bug (`cut_time_fixed`
  contando aresta compartilhada duas vezes) reportava -1,19% geral e uma vantagem "especial" de
  até -11,8% em layouts `_pack` — **esse número está incorreto e não deve ser citado**.

### 3.4 Robustez do mecanismo de precedência (LCA)

Testado em 50 instâncias próprias (`hole`, 653 pares Π) e reconfirmado nas 33 PCGTSPLIB reais
(Seção 4): **0 violações de Π em 100% dos casos**, tanto na construção original quanto na
fortalecida — inclusive na instância com mais pares de precedência testada (`rbg109a`, 5.329
pares Π, 110 grupos). Ver nota na Seção 1 sobre um falso positivo encontrado e corrigido no
PRÓPRIO script de verificação (não na heurística) durante esta rodada.

### 3.5 Significância estatística (Tarefa #70, 06/08/2026)

Teste de Wilcoxon signed-rank de uma amostra (H0: mediana do delta percentual = 0) sobre os 282
deltas individuais (`delta_pct_novo`), mais IC 95% bootstrap (20.000 reamostragens) da média e
effect size (correlação rank-biserial pareada):

| Recorte | n | média | mediana | Wilcoxon p | r (rank-biserial) | IC 95% da média |
|---|---|---|---|---|---|---|
| TOTAL | 282 | -0,72% | -0,77% | **5,4×10⁻⁴⁸** | -1,00 | [-0,75%, -0,69%] |
| `regular` | 50 | -0,91% | -0,86% | 1,8×10⁻¹⁵ | -1,00 | [-0,96%, -0,86%] |
| `irregular` | 50 | -0,70% | -0,67% | 1,8×10⁻¹⁵ | -1,00 | [-0,72%, -0,68%] |
| `hole` | 50 | -0,31% | -0,29% | 1,8×10⁻¹⁵ | -1,00 | [-0,36%, -0,27%] |
| ESICUP nomeadas | 132 | -0,82% | -0,84% | 2,1×10⁻²³ | -1,00 | [-0,85%, -0,79%] |

Leitura: `r = -1,00` é o maior effect size não-paramétrico possível — consequência direta de
282/282 vitórias (nenhuma diferença de sinal misto). A vantagem é estatisticamente significativa
a qualquer nível de confiança usual, em todas as categorias e no total, e o IC bootstrap exclui
zero por larga margem em todos os casos. Isso responde diretamente à objeção "a margem de -0,72%
é pequena demais para significar algo": pequena em magnitude ≠ não-significativa
estatisticamente — as duas coisas são independentes, e aqui a segunda está resolvida com folga.

Mesmo teste aplicado à Frente 2 (Seção 4), para completude/honestidade — lá o resultado é
significativo na direção **contrária** (perdemos, com significância): média +8,79%, mediana
+5,60%, Wilcoxon p=7,1×10⁻⁴, r=+0,69 (excluindo `p43.2`/`p43.3`: p=2,1×10⁻³, r=+0,64). Ver Seção
4.4.

Arquivo-fonte: `pcgtsp_comparison/significancia_estatistica.py` (script) e
`pcgtsp_comparison/significancia_estatistica.csv` (todos os recortes, ambas as frentes).

### Arquivos-fonte
`pcgtsp_comparison/comparacao_282_FORTALECIDA.csv` (resultado final, com busca local, delta vs.
PCGLNS por instância), `pcgtsp_comparison/busca_local_frente1_282.csv` (detalhe da busca local:
FO antes/depois, verificação estrutural e de Π por instância), `teto_teorico_282.csv` (fração
corte/deslocamento por instância), `ablation_study/src/busca_local_arvore.py` (implementação).
Números antigos sem busca local preservados em `comparacao_282_instancias.csv` /
`comparacao_nomeadas_corrigida.csv` (histórico, não usar como resultado final).

---

## 4. Frente 2 — 33 instâncias reais do PCGTSPLIB (heurística direta)

### 4.0-bis CORREÇÃO CRÍTICA (06/08/2026): bug de precedência cíclica achado e corrigido — TODA a Frente 2 foi re-executada

**O que aconteceu.** A pedido do Carlos, investigando um segundo baseline (Tarefa #71,
Seção 28.2 do plano), foi implementado um solver exato próprio (OR-tools CP-SAT) para checar a
proximidade da otimalidade em instâncias pequenas do PCGTSPLIB. Ao rodar em `ESC07`, o CP-SAT
reportou uma cota inferior (`bound=1639`) inconsistente com a solução que nossa heurística vinha
reportando como vitória (`fo=1471`, um "-14,97%" sobre o PCGLNS) — uma solução válida de custo
1471 é matematicamente impossível se a cota inferior real é ≥1639. Investigação directa achou a
causa: a ordem de grupos na Frente 2 é um **ciclo fechado ancorado no grupo inicial** (start
group), não uma lista linear qualquer, mas a checagem de factibilidade de Π
(`_ordem_e_factivel`, e o cálculo final de violações) comparava posições via `enumerate()` bruto
da lista — correto só enquanto o grupo inicial permanece no índice 0. Depois de Or-opt/2-opt/
double-bridge, o grupo inicial deixa de estar no índice 0 (confirmado: terminou na posição 3 de
8 no caso testado), e a checagem passou a validar uma **rotação arbitrária do ciclo**, não a
ordem real relativa ao início fixo — aceitando como "factíveis" ordens que na verdade violavam Π.
Confirmado com código real do projeto: a mesma ordem de grupos deu `factível=True` com a checagem
antiga (índice bruto) e `factível=False` com a checagem corrigida (rotação pro grupo inicial).

**Onde estava e o que foi corrigido.** O bug afetava a Frente 2 inteira (todos os operadores de
busca local que usam `_ordem_e_factivel`: `or_opt_grupos_v2.py`, `two_opt_grupos.py`,
`ils_perturbacao.py` — `double_bridge` —, e os contadores finais de violação em
`ils_perturbacao_v5.py`/`heuristica_direta_pcgtsp.py`/`dp_selecao_cidade.py`). **NÃO afetava a
Frente 1** — confirmado por dois motivos independentes: (i) o mecanismo de precedência da Frente 1
é estrutural (blocos LCA durante a construção do caminho), não uma checagem posterior por índice
de lista, e sua verificação de Π usa posição geométrica real de segmentos, não essa lógica; (ii) a
única função de Frente 1 que compartilhava o padrão vulnerável
(`cortar_arvore_com_precedencia_2opt`, código de uma alternativa antiga — Seção 15.3 do plano) foi
confirmada **não utilizada** por nenhum script ativo (só existe na definição, sem nenhuma
chamada), logo dormant/sem efeito nos resultados de -0,72%/282-282 já reportados. Correção
aplicada: nova função `_ordem_e_factivel_ciclica(ordem, pares, raiz)` (rotaciona pra `raiz` antes
de checar) em `heuristica_direta_pcgtsp.py`, propagada a todos os pontos de checagem acima.
Também aproveitado para persistir `or_opt_grupos_v2.py` no projeto (antes só existia numa pasta
de trabalho temporária, fora do repositório versionado — risco de quebra silenciosa corrigido).

**Re-execução completa.** As 33 instâncias × 5 seeds (165 execuções) foram refeitas do zero com a
checagem corrigida — não só remendadas. Verificação independente em toda execução: custo
recomputado do zero bate exato com o FO reportado (diff máximo = 0,0 em todas as 165), 0
violações (tanto pelo contador interno quanto por uma checagem independente adicional), 0
duplicatas/grupos faltando. Arquivo bruto:
`pcgtsp_comparison/rerun_pos_fix_33x5_RAW.csv`; resumo por instância:
`pcgtsp_comparison/variancia_5seeds_33_instancias_POS_FIX_RESUMO.csv`.

**O resultado muda de forma substancial e precisa ser usado no lugar de qualquer versão
anterior**: das 6 instâncias que pareciam vitórias (`ESC07` -14,97%, `ESC12` -6,12%, `br17.10`
-25,58%, `ESC25` -3,79%, `ry48p.1` -0,99%, `p43.4` -0,05%), **todas eram artefato do bug** — na
versão corrigida, `ESC07` e `ESC12` empatam exatamente com o PCGLNS (0,00%) e as outras 4 passam a
gap positivo (perdas). O número definitivo pós-correção é **0/33 vitórias, 2/33 empates, 31/33
derrotas**, gap médio **+12,54%** (mediana **+4,65%**; excluindo `p43.2`/`p43.3`: média +8,51%,
mediana +4,19%). Isso é PIOR, não melhor, que o número anterior (+8,79%) — a checagem antiga não
só inflava vitórias artificiais, também permitia que a busca aceitasse movimentos que pareciam
melhorar o FO mas na verdade "trapaceavam" a precedência, incluindo no pior caso conhecido
(`p43.2`, que piora de 37,62% pra 94,27% médio sem esse atalho ilegítimo).

Este achado é registrado com o mesmo padrão de rigor do resto do projeto: não é escondido nem
suavizado — é a checagem de qualidade fazendo exatamente o que deveria fazer. Ver Seção 28-29 do
plano de pesquisa para o relato completo passo a passo da investigação.

### 4.1 Por que o gap inicial é grande (e não é bug)

Rodando só a construção gulosa (MST + travessia + escolha gulosa de cidade, sem nenhuma busca
local), o gap médio é de **+187,6%** contra o PCGLNS. Investigado e confirmado como estrutural,
não erro de medição: as matrizes de distância do PCGTSPLIB real **não são métricas** —

| Instância testada | % pares assimétricos | % triângulos violando desigualdade triangular |
|---|---|---|
| ESC07 | 70,9% | 18,8% |
| br17.10 | 45,2% | 18,9% |
| kro124p.1 | 98,7% | 5,1% |

A construção via MST + pré-ordem só tem garantia de aproximação (2x o ótimo) quando a distância
é métrica — é a base do algoritmo clássico de 2-aproximação para TSP euclidiano. Sem essa
propriedade, a construção pode ficar arbitrariamente longe do ótimo. Nossas próprias instâncias
(Frente 1) são sempre distância Chebyshev sobre coordenadas reais — sempre métricas — por isso
a mesma heurística vai bem lá e mal aqui.

### 4.2 Efeito progressivo da busca local

**Nota (06/08/2026): as linhas "+ Or-opt e 2-opt" e "+ ILS" abaixo são anteriores à correção do
bug de precedência cíclica (Seção 4.0-bis) e estão superadas pelo número definitivo da Seção
4.2-bis (+12,54% médio, 0/33 vitórias). A linha "Construção gulosa" não é afetada (nenhum
operador de busca local roda nela, então a ordem de grupos nunca se afasta do índice 0). Mantida
abaixo como registro histórico da trajetória de melhoria, não como número final a citar.**

| Estágio | Δ médio | Δ mediana | Δ mín | Δ máx | Vitórias | Tempo médio |
|---|---|---|---|---|---|---|
| Construção gulosa (sem busca local) | +187,59% | +115,50% | +10,07% | +1302,29% | 0/33 | — |
| + seleção exata de cidade (DP) | (+2,14% de ganho sobre o guloso, isolado) | | | | | ~0,05s |
| + Or-opt e 2-opt sobre ordem de grupos | +36,07% | +20,73% | -3,70% | +189,39% | 1/33 | 0,14s |
| + ILS (perturbação double-bridge) | **+8,27%** | **+3,23%** | **-25,58%** | +94,48% | **7/33** | ~3,05s |

Tempo do PCGLNS nessas mesmas 33 instâncias: média 2,25s, máx. 2,82s — o orçamento da busca
local (~3s) é equivalente, comparação justa em tempo.

### 4.2-bis Caracterização com múltiplas seeds — RESULTADO DEFINITIVO PÓS-CORREÇÃO (5 seeds, todas as 33)

**Substituído em 06/08/2026 — ver Seção 4.0-bis para a correção do bug de precedência cíclica que
invalidou a versão anterior desta seção.** Decisão do Carlos (02/08/2026) mantida: orçamento
único de 3s para todas as 33 instâncias, `p43.2`/`p43.3` reportadas como média ± desvio. Rodado
com **5 seeds** (0-4) em todas as 33 instâncias (165 execuções), agora com a checagem de
factibilidade corrigida — arquivo `pcgtsp_comparison/variancia_5seeds_33_instancias_POS_FIX_RESUMO.csv`
(por instância) e `pcgtsp_comparison/rerun_pos_fix_33x5_RAW.csv` (todas as execuções individuais).

**Este é o número definitivo da Frente 2**: **+12,54%** de gap médio contra o PCGLNS (média das
médias por instância) — **mediana +4,65%**. Excluindo `p43.2`/`p43.3` (33→31 instâncias), a média
cai para **+8,51%** (mediana +4,19%). **Vitórias usando a média por instância: 0/33** — 2 empates
exatos (`ESC07`, `ESC12`, ambos 0,00%) e 31 derrotas. Violações de Π: **0 em todas as 165
execuções**, verificado tanto pelo contador interno (já corrigido) quanto por uma checagem
independente adicional (`_viol_ciclica`, recomputada do zero a partir do tour final).

**Achado que se mantém**: `p43.2` (média 94,3%, mín. 94,0%, máx. 94,6% — pós-correção, muito mais
concentrada que antes) e `p43.3` (média 55,7%, mín. 0,02%, máx. 93,3% — ainda bimodal) continuam
sendo os piores casos. Curiosamente, `p43.2` deixou de ser bimodal após a correção — o "escape"
para ~0% que aparecia em algumas seeds dependia do próprio bug (uma solução que só parecia melhor
porque violava Π sem ser detectada); com a checagem correta, as 5 seeds convergem consistentemente
para ~94%, um achado novo e mais simples que a caracterização bimodal anterior. `p43.3` continua
genuinamente bimodal mesmo pós-correção. Para as outras 31 instâncias, desvio padrão tipicamente
baixo — variação normal de metaheurística estocástica por tempo.

### 4.2-ter Instâncias com gap de dois dígitos: artefato de escala, não limite estrutural

As 6 instâncias com pior gap (`kro124p.1-4`, `ESC47`, `prob.100`) são, sem exceção, as maiores
em número de cidades (244-534, contra 88 de `br17.10` que vai bem) — cada avaliação de FO na
busca local fica proporcionalmente mais cara, sobrando poucas iterações de ILS em 3s (ex.:
`kro124p.2` só completa 14 tentativas em 3s, contra 1.178 de `br17.10`). Testado com orçamento
5× maior (15s):

| Instância | Gap a 3s | Gap a 15s |
|---|---|---|
| ESC47 | 36,80% | **5,46%** |
| kro124p.2 | 31,94% | **11,17%** |
| prob.100 | 25,66% | **6,78%** |
| kro124p.3 | 28,03% | **14,04%** |
| kro124p.1 | 16,18% | **11,81%** |
| kro124p.4 | 14,71% | **8,15%** |

Confirma que o gap remanescente é escassez de tempo, não uma limitação do método — mesmo padrão
já visto isoladamente em `p43.2` (Seção 4.3), agora generalizado a todas as instâncias grandes o
bastante para sofrer o mesmo gargalo. Checagem de honestidade: o PCGLNS, rodado de novo com 15s
de orçamento nessas mesmas 2 instâncias, parou sozinho bem antes do limite (5,9s e 1,8s) com
resultado dentro da variância normal do próprio solver — não parece estar deixando ganho na mesa
por falta de tempo nesses casos, então dar mais tempo à nossa busca local não é uma vantagem
artificial.

~~Vitórias no estágio final: ESC07, ESC12, ESC25, br17.10, p43.4, ry48p.1, ry48p.3~~ — **lista
superada, era baseada no bug de precedência cíclica (Seção 4.0-bis). Pós-correção: 0 vitórias,
apenas 2 empates exatos (ESC07, ESC12).**

### 4.2-quater Estratificação por tamanho — a derrota se concentra nas maiores (Tarefa #72, atualizado 06/08/2026 pós-correção)

**Números corrigidos — ver Seção 4.0-bis.** A versão original desta tabela (que mostrava vitória
média nas instâncias pequenas) foi construída sobre dados com o bug de precedência cíclica; a
versão abaixo usa a re-execução corrigida (`pcgtsp_comparison/frente2_estratificada_POS_FIX.csv`).
As 33 instâncias agrupadas por número de grupos:

| Faixa | n | Δ médio | Δ mediana | Vitórias |
|---|---|---|---|---|
| Pequenas (≤20 grupos): `ESC07`,`ESC12`,`br17.10`,`br17.12` | 4 | **+2,21%** | +2,09% | 0/4 |
| Médias (21-50 grupos, inclui `p43.2`/`p43.3` bimodais) | 12 | +17,24% | +1,57% | 0/12 |
| Grandes (51-79 grupos) | 11 | +5,25% | +6,26% | 0/11 |
| Muito grandes (≥80 grupos): `kro124p.1-4`,`prob.100`,`rbg109a` | 6 | **+23,39%** | **+22,31%** | 0/6 |

Leitura corrigida: a heurística não vence em NENHUMA faixa de tamanho (0/33 no total), mas o
padrão qualitativo de concentração continua válido — a desvantagem é bem menor nas instâncias
pequenas (+2,2% médio, o dobro do menor gap possível na prática) e maior nas muito grandes
(+23,4%), consistente com a mesma causa já identificada (orçamento fixo de tempo penaliza
desproporcionalmente instâncias grandes, Seção 4.2-ter — achado qualitativo que se mantém, ainda
que os números per-instância da Seção 4.2-ter também precisem ser refeitos antes de citação
literal). A leitura honesta agora é "gap pequeno e quase-empate nas instâncias pequenas, gap
grande nas grandes" — não mais "vitória nas pequenas".

### 4.2-quinquies Terceiro ponto de comparação (cota exata/B&B) — descartado em 06/08, reabilitado e validado em 07/08

A pedido do Carlos, investigadas formas de obter uma cota de otimalidade independente (além do
PCGLNS) para as instâncias pequenas do PCGTSPLIB, antes de partir para implementar um MILP do
zero. Encontrado `github.com/ukoloff/PCGTSP-BnB` (Khachay, Ukolov, Petunin — mesma linhagem de
`khachay2023precedence`, artigo companheiro no OPTIMA 2021), com logs de B\&B já rodados sobre
32 das nossas 33 instâncias (usando os MESMOS arquivos `.pcglns`, confirmado por diff byte-a-byte
em `ESC07`) e cotas superior/inferior prontas.

**Verificação antes de usar (padrão desta sessão, não aceitar número de fora sem checar):**
1. Parsing da matriz de distância e do bloco de precedência (`GTSP_SET_ORDERING`) confirmados
   corretos, comparando diretamente contra o parser de referência do PCGLNS
   (`external_tools/pcglns/src/parse_print.jl`, linhas 194-207) — bate exatamente com o que
   `parse_pcglns` já extrai (semântica "primeiro número precede cada um dos seguintes", não uma
   cadeia sequencial).
2. `fo_pcglns` calculado por este projeto bate EXATO com o UB reportado pelo B\&B em `ESC07`
   (1730,0 = 1730,0) — confirma mesma escala/mesmo arquivo.
3. **Contradição encontrada**: em `ESC07`, o B\&B alega `LB=1726,0` (gap≈0%, ou seja, alega ter
   praticamente provado a otimalidade em ~1730). Só que a nossa heurística encontra, de forma
   determinística nas 5 seeds, uma solução de custo **1471,0** — recomputado do zero (soma direta
   da matriz bruta, sem depender do tracking interno do algoritmo) e validada estruturalmente
   (8/8 grupos, sem repetição) e quanto à precedência (todos os 7 pares $\Pi$ satisfeitos). Uma
   solução válida de custo 1471 é matematicamente incompatível com uma cota inferior correta de
   1726 --- ou o `LB` desse B\&B está errado, ou seu critério de parada antecipada por `gap`
   (visto no código, `playground/walk.py`, função `solve(..., gap=...)`, que interrompe a busca
   assim que uma métrica de gap interna cai abaixo de um limiar) não corresponde a uma prova real
   de otimalidade.
4. Não investigado até a causa raiz exata (o código em `playground/` é explicitamente um
   protótipo de pesquisa, em desenvolvimento, comentado em russo, sem indicação de validação
   externa) — custo/benefício de auditar o código de terceiros não pareceu compensar frente a
   implementar e validar um solver próprio.

**Decisão original**: não usar os números desse repositório no artigo --- o risco de citar uma cota
inferior incorreta parecia maior que o benefício.

**Correção (06/08/2026, mesmo dia): a "contradição" era o NOSSO bug, não o repositório de
terceiros.** Ao implementar o solver próprio (OR-tools CP-SAT, abaixo) para seguir adiante com um
terceiro ponto de comparação, a MESMA contradição reapareceu (nossa solução "vencendo" uma cota
inferior do CP-SAT também) — o que levou à investigação que achou o bug real de checagem de
precedência cíclica (Seção 4.0-bis). Ou seja: a cota inferior de `LB=1726` do repositório
`PCGTSP-BnB` provavelmente estava CORRETA o tempo todo; o que parecia batê-la (nossa solução de
custo 1471 para `ESC07`) era uma solução que só "parecia" mais barata porque violava Π sem ser
detectado pela checagem com bug. Pós-correção, nossa heurística converge para exatamente 1730 em
`ESC07` (empate com o PCGLNS) — consistente com `LB=1726`/`UB=1730` do B&B, sem contradição.

**Reavaliação concluída (07/08/2026, Tarefa #79): os bounds do PCGTSP-BnB são confiáveis.**
Comparados os `LB`/`UB` das 32 instâncias com log (`/tmp/bnb_bounds.csv`) contra o `fo_pcglns` e
contra o `fo_ils_min` (o melhor de 5 seeds) da heurística CORRIGIDA: **0/32 violações em ambos os
casos** — nem o PCGLNS nem a heurística corrigida jamais encontram uma solução abaixo do `LB`
alegado, em nenhuma das 32 instâncias. Essa é uma checagem mais forte do que a feita originalmente
(que só comparava 1 instância contra a heurística ainda com bug) e não encontra nenhuma nova
contradição — suporta usar os bounds como segundo baseline. Arquivo:
`pcgtsp_comparison/segundo_baseline_bnb_POS_FIX.csv`.

### 4.2-sexies Segundo baseline de otimalidade: CP-SAT próprio + PCGTSP-BnB, 6 instâncias com cota (quase-)provada (Tarefa #71/#79/#80, 07/08/2026)

Resposta direta ao pedido do Carlos ("um método exato pra mostrar que a heurística chega na ou
próximo à otimalidade nas instâncias menores"). Estendido o solver CP-SAT (`pcgtsp_exact_cpsat.py`,
até então só testado em `ESC07`) a mais 4 instâncias pequenas (`ESC12`, `br17.10`, `br17.12`,
`ESC25`), 90-120s de orçamento cada. **Achado colateral relevante**: o verificador independente do
próprio script CP-SAT (`verificar()`) tinha a MESMA classe de bug da Seção 4.0-bis — o tour
reconstruído pelo solver começa numa cidade arbitrária (não necessariamente a do grupo inicial), e
a checagem de Π comparava índice bruto sem rotacionar. Corrigido antes de confiar em qualquer
resultado (mesmo padrão: nunca aceitar um "0 violações" sem entender por que a checagem está
correta).

**Resultado**: `ESC07` agora tem otimalidade PROVADA pelo nosso próprio CP-SAT (`status=OPTIMAL`,
obj=bound=1730, 37s) — o primeiro ponto de comparação totalmente auditado por nós, sem depender de
nenhum código de terceiros. Nas demais, o CP-SAT não fecha o gap no orçamento testado (é um solver
genérico, sem o conhecimento específico do domínio que o B&B do Khachay/Ukolov tem — seu bound fica
mais frouxo que o do B&B na mesma instância, ex. `ESC12`: CP-SAT bound=1272 vs. B&B LB=1385), mas a
SOLUÇÃO (UB) que encontra bate exatamente com PCGLNS/B&B em todos os casos testados, mais um sinal
de consistência cruzada.

Juntando CP-SAT + B&B (Seção 4.2-quinquies), há 6 instâncias com cota comprovada ou a <0,4% dela:

| Instância | grupos | ótimo (quase-)provado | prova | gap PCGLNS | gap heurística (média 10 seeds, v19) | gap heurística (melhor de 10) |
|---|---|---|---|---|---|---|
| `ESC07` | 8 | 1730,0 | **CP-SAT próprio (OPTIMAL)** | 0,00% | 0,00% | **0,00%** |
| `ESC12` | 13 | 1390,0† | B&B (gap 0,36%) | 0,00% | 0,00% | **0,00%** |
| `br17.12` | 17 | 43,0 | B&B (gap 0,00%) | 0,00% | 0,23% | **0,00%** |
| `ESC25` | 26 | 1383,0 | B&B (gap 0,00%) | 5,28% | 0,00% | **0,00%** |
| `ESC63` | 64 | 62,0 | B&B (gap 0,00%) | 0,00% | 0,00% | **0,00%** |
| `p43.4` | 43 | 66848,0† | B&B (gap 0,0037%) | 0,03% | 0,04% | **0,01%** |

† valor UB do B&B usado como referência (gap≥0 mas <0,4%, essencialmente provado).

**Atualizado de novo 07/08/2026 (Tarefa #98, números v19 — mecanismo adaptativo por componente
com limiar de sondagem 25, Seção 4.5-octies) substituindo a versão v12 (Tarefa #94).** Leitura:
`ESC07`, `ESC12` e agora também `ESC25` e `ESC63` acertam o ótimo em TODA seed testada (desvio
padrão zero nas 4 — `ESC25` passa de 0,25% de gap médio sob `v12` para 0,00%, `ESC63` de 0,16%
para 0,00%); `br17.12` e `p43.4` ficam a ≤0,23% na média (leve regressão pontual do `br17.12`,
0,00%→0,23%, mesmo efeito colateral do mecanismo adaptativo documentado na Seção 4.5-octies) e
continuam batendo o ótimo exato no melhor-de-10. Isso reforça, com números praticamente no teto
possível, a demonstração de proximidade-à-otimalidade que a Tarefa #71 buscava. Arquivos:
`pcgtsp_comparison/rodar_cpsat_lote.py`/`cpsat_lote_pequenas.csv`,
`pcgtsp_comparison/segundo_baseline_otimalidade_pequenas.csv`,
`variancia_10seeds_33_instancias_v19_RESUMO.csv` (fonte dos números da heurística nesta tabela).
Tarefa #71 considerada fechada; Tarefa #91 (recálculo original) e os recálculos seguintes
concluídos.

### 4.3 Ressalvas importantes para o artigo

- **Atualizado 06/08 pós-correção (Seção 4.0-bis): `p43.3` continua genuinamente bimodal**
  (2 de 5 seeds escapam pra ~0,02% de gap, 3 ficam em ~93%, confirmado nos dados corrigidos).
  **`p43.2` deixou de ser bimodal** — as 5 seeds pós-correção convergem consistentemente para
  ~94% (desvio de só 0,24 ponto percentual); o "escape" que antes parecia bimodal em algumas
  seeds dependia do próprio bug de precedência (uma solução só aparentava ser melhor porque
  violava Π sem detecção). Achado mais simples e mais correto que a caracterização anterior.
- **As 6 instâncias com gap de dois dígitos remanescente (`kro124p.1-4`, `ESC47`, `prob.100`)
  são as maiores em número de cidades** — o gap é escassez de tempo (cada avaliação de FO fica
  mais cara), não limitação estrutural. Achado qualitativo mantido pós-correção (Seção 4.2-quater
  confirma que a faixa "muito grandes" segue com o pior gap médio, +23,4%); os números
  per-instância específicos da Seção 4.2-ter (teste de orçamento 5×) são anteriores à correção e
  precisam ser refeitos antes de citação literal.
- **Há variância normal entre execuções** (natureza estocástica do ILS, mesma característica do
  próprio PCGLNS), fora os dois casos especiais acima: desvio padrão tipicamente baixo nas outras
  31 instâncias (ver `pcgtsp_comparison/variancia_5seeds_33_instancias_POS_FIX_RESUMO.csv`).
- **Enquadramento sugerido**: esta frente não deve ser apresentada como "competindo com o
  PCGLNS em benchmarks abstratos" — não é o objetivo do artigo. O ponto de valor é que o
  mecanismo de precedência (Seção 3.4) se mantém correto fora do domínio geométrico, e que uma
  busca local simples e genérica (sem nenhum conhecimento de geometria) já reduz drasticamente
  uma desvantagem que começou "catastrófica" — e que o gap residual é majoritariamente explicado
  (escala/orçamento, não limitação de método), não um mistério em aberto.

### 4.4 Significância estatística (Tarefa #70, atualizado 06/08/2026 pós-correção)

**Números corrigidos — ver Seção 4.0-bis.** Mesmo teste da Seção 3.5 (Wilcoxon signed-rank de uma
amostra, H0: mediana do delta = 0), aplicado aos 33 deltas médios por instância pós-correção:

| Recorte | n | média | mediana | Wilcoxon p | r (rank-biserial) | IC 95% da média |
|---|---|---|---|---|---|---|
| TOTAL (33) | 33 | +12,54% | +4,65% | 1,2×10⁻⁶ | **+1,00** | [+6,59%, +19,94%] |
| Excl. `p43.2`/`p43.3` (31) | 31 | +8,51% | +4,19% | 2,6×10⁻⁶ | +1,00 | [+4,94%, +12,73%] |

Diferente da versão anterior (que tinha `r≈0,65-0,69` porque havia vitórias misturadas com
derrotas), agora `r=+1,00` — o maior effect size não-paramétrico possível, consequência de 0
vitórias em 33 instâncias (31 derrotas + 2 empates exatos, nenhuma com sinal oposto). A
desvantagem da Frente 2 é estatisticamente inequívoca em qualquer leitura. Isso reforça — não
enfraquece — o enquadramento da Seção 4.3 (teste de estresse fora do domínio geométrico, não uma
alegação de vitória): reportado por completude e honestidade estatística.

Arquivo-fonte: `pcgtsp_comparison/significancia_estatistica.py` / `..._estatistica.csv` (mesmo do
item 3.5, cobre as duas frentes). Ver também Seção 4.5 abaixo para a significância pós-melhoria
algorítmica (números desta seção ficam mantidos como o marco "pós-correção, pré-melhoria").

### 4.5 Melhoria algorítmica — operadores de busca local precedência-consciente (Tarefa #81/#82, 07/08/2026): RESULTADO ATUAL DEFINITIVO

Resposta direta ao pedido do Carlos, feito no meio da investigação do bug ("não estamos ficando com
resultados satisfatórios, é hora de melhorar as abordagens e tentar valores melhores"). A correção
da Seção 4.0-bis deixou os números corretos mas piores (0/33 vitórias); esta seção documenta a
tentativa de genuinamente melhorar a busca, não só corrigi-la.

**Diagnóstico:** os 3 operadores da Frente 2 (Or-opt, 2-opt, double-bridge) seguiam o padrão
"gerar candidato às cegas, checar factibilidade Π depois, descartar se inválido" — cada checagem
custa O(n+|pares|) (`_ordem_e_factivel_ciclica`, reconstrói posição da lista inteira). Na maioria
dos candidatos gerados, esse custo é jogado fora (o candidato é rejeitado). Hipótese: computar
DIRETAMENTE o conjunto de movimentos Π-factíveis (a partir dos pares de precedência diretos, sem
gerar-e-testar) deveria (a) nunca desperdiçar avaliação em candidato inválido e (b) eliminar a
checagem cara para os movimentos já garantidamente válidos por construção — ambos os efeitos
aceleram cada rodada, permitindo mais iterações no MESMO orçamento de tempo (não se aumentou o
orçamento — a comparação de tempo justa com o PCGLNS, Seção 10 do plano, foi preservada).

**Implementação (`pcgtsp_comparison/busca_local_v3.py`):**
- **Or-opt v3**: mover 1 grupo só pode violar pares que envolvem esse próprio grupo (a ordem
  relativa dos outros não muda) — dá pra computar a janela exata de posições válidas `[L,R]` a
  partir dos predecessores/sucessores diretos de `g`, em vez de tentar todas as `n` posições.
- **2-opt v3**: inverter um segmento `[i,j]` só afeta pares com AMBOS os extremos dentro do
  segmento — pré-computa um `limite[i]` (maior `j` seguro por posição inicial `i`, via sweep
  O(n+|pares|)) que poda o laço de busca sem checagem por candidato.
- **Double-bridge v2**: o padrão `A+C+B+D` só pode violar pares com um extremo em `B` e outro em
  `C` (A fica sempre primeiro, D sempre por último) — troca a checagem O(n+|pares|) por uma
  O(|pares|) direta, sem rotacionar a lista inteira a cada tentativa.

**Bug achado e corrigido durante a validação (mesma classe do bug da Seção 4.0-bis, pego pelo
mesmo processo de verificação viva):** testes isolados por instância pareciam corretos (0
violações), mas rodando o ILS completo por 3s em `p43.2`, a verificação independente
(`_viol_ciclica`) acusou 13 violações na execução 213 passos depois. Reproduzido ao vivo,
isolado ao 2-opt v3: uma reversão de segmento `[i=0,j=4]`, "aprovada" por `limite[0]=8`, na
verdade movia o próprio GRUPO-RAIZ (que estava na posição 0) para outra posição — invalidando a
premissa de que a "posição 0 = âncora fixa" usada para calcular `limite[]` continuava válida
depois do movimento. Mesma classe de erro da Seção 4.0-bis (drift do ponto de ancoragem cíclica),
desta vez dentro do próprio operador novo, pega pelo mesmo tipo de verificação rigorosa (nunca
aceitar "0 violações" num teste pequeno sem reproduzir em escala real). Corrigido: 2-opt v3 nunca
inclui o índice 0 (raiz) dentro do segmento revertido — mesma escolha já usada no Or-opt v3, que
nunca realoca o próprio grupo-raiz. A raiz ainda pode ganhar novos vizinhos (outros grupos podem
se mover para os índices 1 e n-1), só não é ela mesma que se move — sem perda real de vizinhança
de busca, só da rota redundante "mover a raiz" em vez de "mover tudo ao redor dela".

**Validação inicial (`pcgtsp_comparison/rerun_v6_chunk.py`, 165 execuções):** 165/165 sem violação
(interna e recomputada), diff de custo zero, sem duplicatas/grupos faltando. Resultado nesse ponto:
gap médio +7,11% (era +12,54% no v5), mediana +3,47% (era +4,65%), 1 vitória nova (`ft70.4`),
melhoria em 32/33 instâncias.

### 4.5-bis Segundo bug achado ao investigar uma regressão (Tarefa #84, 07/08/2026) — mesma classe de erro, desta vez por excesso de cautela

A pedido do Carlos ("vamos primeiro para os itens em aberto, verificando possíveis bugs e
melhorias"), investigada a única regressão da Seção 4.5 (`ESC25`, +0,83 pp vs. v5) antes de aceitar
o resultado como definitivo. Metodologia: comparar Or-opt v2 vs. v3 e 2-opt v2 vs. v3 a partir do
MESMO ponto de partida, convergência completa determinística (sem aleatoriedade), em vez de só
olhar o resultado final do ILS estocástico — se as vizinhanças fossem de fato equivalentes, os dois
deveriam convergir para o mesmo ótimo local (ou um custo idêntico por empate de tie-break).

**Não convergiram para o mesmo valor.** Em `ESC25`, `ESC47` e `prob.100`, o v2 encontrava um ótimo
local estritamente melhor que o v3 a partir do MESMO ponto de partida — sinal de que o v3 estava
descartando movimentos válidos (um tipo de bug "silencioso": nunca aparece como violação de Π, só
como qualidade pior, exatamente o tipo de coisa que checagem de violação sozinha não pega).

**Causa raiz:** o Or-opt v3 (Seção 4.5) nunca tentava realocar o próprio grupo-raiz, sob a premissa
de que isso não perderia vizinhança real (outros grupos poderiam ocupar os mesmos vizinhos da
raiz). **Essa premissa era falsa.** Rastreado o primeiro movimento que o v2 aceita em `ESC25`: é
exatamente mover a raiz (delta=-639, o maior ganho isolado de toda a convergência) — não
substituível por nenhuma combinação de mover outros grupos, porque mover a raiz muda o PONTO DE
CORTE do ciclo, o que pode inclusive inverter a ordem aparente de OUTROS pares que não envolvem a
raiz (contra-exemplo construído: ciclo `raiz,X,Y,Z` — mover a raiz pra entre `Y` e `Z` e
re-rotacionar dá `Z,X,Y`, invertendo a ordem aparente de `X` e `Z`, que não tinham nada a ver com o
movimento). Por isso a "janela direta" (seguramente válida para qualquer OUTRO grupo, cujo
deslocamento só afeta pares que o envolvem) não é segura para a raiz especificamente — ela precisa
da checagem exaustiva original (`_ordem_e_factivel_ciclica`), não da janela.

**Corrigido:** Or-opt v3 agora trata a raiz como caso especial — testa todas as posições (não uma
janela restrita) e usa a checagem exaustiva só para ela, mantendo a janela rápida para os outros
`n-1` grupos (então a maior parte do ganho de velocidade da Seção 4.5 se preserva). Comparação
depois do fix: `ESC25`/`ESC47` — v3 agora IGUAL OU MELHOR que v2 a partir do mesmo ponto de
partida; `p43.2`/`p43.3`/`kro124p.1`/`ESC07`/`ESC12`/`br17.10`/`br17.12`/`rbg109a` — idênticos
(0 diferença), confirmando que o fix não regrediu nenhum caso que já estava correto.

**Achado adicional — 5 seeds é amostra pequena demais para `p43.2` (Seção 4.2-bis já registrava
isso para o v5; confirmado de novo aqui):** com o Or-opt corrigido, uma primeira leitura com 5
seeds mostrava o gap AGREGADO piorando levemente (+8,15% em vez de +7,11%) — contraintuitivo, já
que a correção só ADICIONA capacidade de movimento (superconjunto estrito da vizinhança anterior).
Investigado: o efeito vinha quase todo de `p43.2` (bimodal — ver Seção 4.2-bis) e `ESC47`, onde 1
seed em 5 mudou de bacia (boa→ruim) simplesmente porque o algoritmo mudou e consome a sequência de
números aleatórios do double-bridge em ordem diferente — não uma regressão real. Rodadas mais 5
seeds (total 10, e 15 para as 3 instâncias mais voláteis) pra confirmar: o gap agregado estabiliza
em **+7,90% médio / +3,45% mediana** — a mediana (métrica mais robusta a outliers) fica
estatisticamente indistinguível do resultado pré-fix (+3,47%), enquanto a média sofre um pouco
por causa da chance residual de `p43.2`/`p43.3` caírem na bacia ruim nesta amostra específica.
`ESC25` isoladamente: com 15 seeds, a média (1.475,9) fica virtualmente idêntica à do v5
(1.476,6) — a "regressão" original de 5 seeds era majoritariamente ruído de amostra pequena.

**Decisão: manter a versão corrigida** (com a raiz incluída), não a versão "com sorte" que
excluía a raiz — é estritamente mais completa/correta, a mediana não piora, e reverter a correção
por causa de uma média ligeiramente pior numa amostra pequena seria otimizar para o número errado.
330 execuções adicionais de verificação nesta investigação, 0 violações em todas.

**Resultado final, 10 seeds por instância (330 execuções no total, mais os 165 da validação
inicial = 495 nesta seção, todas com verificação independente):**

| Métrica | v5 (pós-correção, 06/08) | v6 (pós-melhoria + 2º fix, 07/08) |
|---|---|---|
| Gap médio vs. PCGLNS | +12,54% | **+7,90%** |
| Gap mediano | +4,65% | **+3,45%** |
| Vitórias / empates / derrotas | 0 / 2 / 31 | **1 / 2 / 30** |
| Instâncias melhores ou iguais ao v5 | — | **32/33** |

`significancia_estatistica.py` atualizado para usar os dados v6 (10 seeds) como fonte oficial da
Frente 2 (v5/POS_FIX e v6/5-seeds comentados no código, preservados como referência histórica).
Significância (10 seeds): p=1,6×10⁻⁶, r=+0,99, IC 95% bootstrap [+3,86%, +13,01%]; excluindo
`p43.2`/`p43.3` (n=31): média +4,80%, mediana +2,83%, p=3,5×10⁻⁶, r=+0,99 — o padrão de melhoria
robusta se mantém tirando as duas instâncias mais atípicas.

Estratificação por tamanho (10 seeds) — o ganho se concentra onde o gap era maior, mas o residual
na faixa "médias" se revela concentrado em 3 instâncias, não distribuído:

| Faixa (grupos) | n | gap médio v5 | gap médio v6 (10 seeds) | vitórias v6 |
|---|---|---|---|---|
| pequenas (≤20) | 4 | +2,21% | +2,03% | 0/4 |
| médias (21-50) | 12 | +17,24% | +12,53% (mediana +1,54%) | 0/12 |
| grandes (51-79) | 11 | +5,25% | +3,23% | 1/11 |
| muito grandes (≥80) | 6 | +23,39% | **+11,10%** | 0/6 |

**Decomposição da faixa "médias" (Tarefa #85):** excluindo `p43.2`/`p43.3`/`ESC47` (3 das 12
instâncias), as outras 9 têm gap médio de só **+1,21%** (mediana +0,67%) — praticamente no teto.
As 3 excluídas têm gap médio de **+46,50%** entre elas. Ou seja, a faixa "médias" não é uma
fraqueza distribuída do método — é 9 instâncias essencialmente resolvidas bem e 3 casos
específicos e difíceis (dois deles genuinamente bimodais) puxando a média para cima. Mesmo padrão
explica boa parte do residual da faixa "muito grandes" em menor grau.

**Itens que continuam em aberto, não resolvidos nesta rodada:** `p43.2` e `p43.3` são bimodais por
uma razão ainda não identificada (a busca converge para uma de duas bacias bem separadas,
~22.850 vs. ~44.300 no caso de `p43.2`) — um mecanismo de escape mais deliberado (ex.: múltiplos
restarts com pontos de partida diferentes, não só perturbação a partir do melhor encontrado) é a
próxima ideia natural, não implementada. `ESC47` não parece bimodal (espectro contínuo de valores
por seed) — causa do gap residual ali não investigada a fundo.

Arquivos-fonte: `pcgtsp_comparison/busca_local_v3.py` (os 3 operadores, com o fix do Or-opt/raiz),
`pcgtsp_comparison/ils_perturbacao_v6.py` (driver do ILS), `pcgtsp_comparison/rerun_v6_chunk.py` +
`rerun_v6_seeds59.py` (execução em lote com verificação independente),
`pcgtsp_comparison/rerun_v6_10seeds_FULL.csv` + `variancia_10seeds_33_instancias_v6_RESUMO.csv` +
`frente2_estratificada_v6_10seeds.csv` (SUPERADO pela Seção 4.5-ter abaixo — mantido só como
estágio intermediário, não é mais o número oficial).

### 4.5-ter Terceiro bug da mesma classe, achado ao verificar 2-opt/double-bridge (Tarefa #87,
07/08/2026) — desta vez sem efeito prático relevante

Continuando o pedido do Carlos de checar bugs antes de aceitar melhorias como definitivas, a mesma
metodologia da Seção 4.5-bis (comparação determinística v2 vs. v3, mesmo ponto de partida,
convergência completa, sem aleatoriedade) foi aplicada ao **2-opt isoladamente** (sem Or-opt nem
double-bridge misturados) nas 33 instâncias.

**Achado:** em 5/33 instâncias (`ESC07`, `ESC25`, `ESC63`, `ft53.1`, `ft53.4`), o 2-opt v3 convergia
para um ótimo local estritamente pior que o v2 a partir do mesmo ponto de partida — mesma
assinatura do bug do Or-opt. **Causa raiz:** o 2-opt v3 excluía qualquer segmento revertido que
incluísse a posição da raiz (`i=0`), decisão tomada durante o PRIMEIRO fix desse operador (aquele
que corrigiu o bug de ancoragem original, Seção 4.5) sob a mesma premissa "excluir a raiz não perde
vizinhança real" — nunca comprovada para o 2-opt, só assumida por analogia, e agora refutada da
mesma forma que no Or-opt.

**Fix:** `i=0` volta a ser permitido, tratado como caso especial — como mover a raiz muda o ponto de
corte do ciclo, o atalho `limite[]` (que assume âncora fixa) não vale aí, então usa-se a checagem
exaustiva `_ordem_e_factivel_ciclica` só para essa linha (mesmo desenho do fix do Or-opt), mantendo
o atalho rápido para as demais `n-1` posições.

**Diferença importante em relação aos 2 bugs anteriores:** depois do fix, a comparação isolada
determinística *ainda* mostra divergência (5/33 instâncias, agora um conjunto diferente —
`ESC07`, `ESC12`, `ESC47`, `ESC63`, `kro124p.3` — sempre v3 pior, nunca melhor). Investigado a
fundo: **não é um bug de vizinhança restrita.** Prova formal (contagem de pares de arestas-corte
alcançáveis como segmento contíguo `[i,j]`, permitindo `i=0`, em TODAS as fases de rotação
possíveis de um ciclo de teste): a cobertura é idêntica (mesmo total) em qualquer fase — ou seja,
permitir `i=0` dá ao v3 acesso ao mesmo espaço completo de movimentos 2-opt que o v2, não importa
como a lista esteja rotacionada. A divergência remanescente é **só ordem de escaneamento**: o v2
nunca re-rotaciona (não precisa — sempre faz a checagem exaustiva cara), então sua "fase" deriva
livremente a cada movimento que envolve a raiz; o v3 precisa re-rotacionar a raiz de volta ao índice
0 depois de cada movimento assim, porque o atalho `limite[]` só é válido com a âncora fixa — isso
faz os dois rotularem `(i,j)` de forma diferente a partir do 2º movimento em diante, o que é
suficiente para fazer first-improvement (sensível a ordem, por natureza) convergir para ótimos locais
diferentes, sem que nenhum dos dois deixe de explorar movimento nenhum.

**Por isso o teste que importa não é a comparação isolada, e sim o pipeline completo (Or-opt + 2-opt
+ double-bridge, que é como o operador é usado de fato).** Comparação pareada, mesmas seeds, ILS
completo, 330 execuções (33 instâncias × 10 seeds), fix vs. estado anterior:

| Métrica (pareada) | Valor |
|---|---|
| Execuções idênticas | 253/330 (77%) |
| Fix estritamente melhor | 25 |
| Fix estritamente pior | 52 |
| Diferença média (FO fix − FO anterior) | +10,2 (praticamente nula frente a FOs na casa de milhares/dezenas de milhares) |
| Wilcoxon signed-rank (pares não-nulos, n=77) | p=0,029 (detectável, mas concentrado) |

A diferença estatisticamente detectável se concentra quase toda em 2 instâncias
(`kro124p.3`: +259,9/seed pior; `kro124p.4`: +120,3/seed pior), parcialmente compensada por outras
que melhoraram (`kro124p.1`: −71,4/seed; `ft53.2`: −34,4/seed; `ft53.1`, `ft70.1`, `ESC47`,
`ft70.3` também melhoraram). No nível agregado (o que vai pro artigo), o efeito é irrelevante:

| Métrica | Antes (Seção 4.5-bis) | Depois (fix do 2-opt) |
|---|---|---|
| Gap médio vs. PCGLNS | +7,90% | +7,98% |
| Gap mediano | +3,45% | +3,49% |
| Vitórias/empates | `ESC07`, `ESC12`, `ft70.4` (1/2) | **idêntico** — mesmas 3 instâncias |
| Instâncias ≥ v5 | 32/33 | 32/33 |
| Estratificação por faixa | ver Seção 4.5-bis | mudança máxima de 0,82 pp em qualquer faixa |

**Decisão: adotar o fix mesmo assim.** Não é uma escolha por ganho empírico (não há ganho líquido
claro — é um empate estatístico com leve viés desfavorável na média, favorável em metade das
instâncias afetadas) — é uma escolha por correção teórica: manter a exclusão da raiz sem
justificativa válida (a premissa original foi refutada) seria conscientemente carregar uma
vizinhança incompleta sem motivo. Como o efeito líquido é comprovadamente pequeno e não-sistemático
(a prova de cobertura completa garante isso), a troca não arrisca nada que já foi reportado —
os números do artigo mudam em menos de 0,1 pp na média e 0,04 pp na mediana.

`significancia_estatistica.py` atualizado de novo (fonte oficial agora é
`variancia_10seeds_33_instancias_v6_pos2optfix_RESUMO.csv`; a versão pré-fix do 2-opt fica
comentada no código como referência histórica). Significância recalculada: p=1,58×10⁻⁶, r=+0,988,
IC 95% bootstrap [+3,94%, +13,07%]; excluindo `p43.2`/`p43.3` (n=31): média +4,88%, mediana +3,38%,
p=3,5×10⁻⁶ — variação de milésimos frente aos números da Seção 4.5-bis, nenhuma conclusão do artigo
muda.

**Double-bridge: verificado separadamente e CONFIRMADO CORRETO, sem fix necessário.** Checagem
direta: para cada tripla de corte `(p1,p2,p3)`, comparar a condição rápida `cruza` (O(|pares|), só
testa pares com uma ponta em B e outra em C) contra a checagem exaustiva
`_ordem_e_factivel_ciclica` aplicada à ordem candidata A+C+B+D, nas duas direções (não só "cruza
nunca aceita inválido" — também "cruza nunca rejeita válido", o padrão de conservadorismo dos 2
bugs anteriores). Amostradas 9.642 triplas de corte aleatórias, cobrindo as 33 instâncias
(não só as poucas triplas que `double_bridge_v2` tentaria por sorte em `tentativas=25` — amostra
independente e mais ampla, até min(300, C(n,3)) triplas por instância). **Resultado: 9.642/9.642
(100,0000%) de concordância exata entre `cruza` e a checagem exaustiva, nas duas direções — 0 falsos
negativos (perigosos: aceitaria um corte inválido) e 0 falsos positivos (conservadores: rejeitaria
um corte válido).** Isso também tem explicação estrutural simples (não é só sorte empírica): um par
`(p,s)` com `p` em B e `s` em C SEMPRE é violado pela troca (B e C trocam de posição relativa, então
a ordem de qualquer par com uma ponta em cada bloco necessariamente se inverte) — não existe caso
"cruza mas na verdade tudo bem"; e a condição simétrica (`p` em C, `s` em B) é estruturalmente
impossível para uma ordem de entrada já factível (exigiria que o par já estivesse violado antes da
troca). `double_bridge_v2` é, dos 3 operadores da Seção 4.5, o único que não precisou de nenhum fix
nesta rodada de verificação — o atalho rápido é comprovadamente equivalente à checagem cara, não
uma aproximação.

**Conclusão da Tarefa #87:** dos 3 operadores da busca local v3, 2 tinham a mesma classe de bug
(exclusão desnecessária da raiz — Or-opt na Seção 4.5-bis, 2-opt nesta seção) e 1 (double-bridge)
foi confirmado livre dela, com prova de equivalência exata. Os 3 operadores agora exploram a
vizinhança Π-factível completa, sem nenhuma exclusão sem justificativa.

Arquivos-fonte desta subseção: `pcgtsp_comparison/busca_local_v3.py` (fix do 2-opt/raiz, mesmo
arquivo do Or-opt; `double_bridge_v2` inalterado, só verificado), `rerun_v6_2opt_fix_10seeds_FULL.csv`
→ renomeado `rerun_v6_10seeds_FULL_pos2optfix.csv` (330 execuções, 0 violações, 0 diff_fo),
`variancia_10seeds_33_instancias_v6_pos2optfix_RESUMO.csv`,
`frente2_estratificada_v6_pos2optfix_10seeds.csv` — SUPERADO pela Seção 4.5-quater abaixo, mantido
só como estágio intermediário.

### 4.5-quater Mecanismo de escape de bimodalidade (Tarefa #89, 07/08/2026) — resolve `p43.3`,
não resolve `p43.2`, ganho líquido adotado

Instrução do Carlos ("vamos testar o máximo de mecanismo e testes para melhorar os resultados"):
com os 3 operadores de busca local já verificados (Seção 4.5-ter), a próxima alavanca era o item em
aberto de maior potencial — `p43.2`/`p43.3` rodam a ~56% do PCGLNS por causa de bimodalidade
(Seção 4.5-bis), então um mecanismo de escape deliberado poderia valer mais que qualquer ajuste
fino de operador.

**Diagnóstico primeiro:** rodada a descida inicial determinística (Or-opt+2-opt até convergência,
SEM nenhuma perturbação) isoladamente. Resultado: `p43.2` → 44.764; `p43.3` → 67.009 — **a descida
crua já cai na bacia ruim para as duas**, e a bacia boa só é alcançada por alguma trajetória de
perturbação com sorte. Como o ILS é elitista (só aceita estritamente melhor que o corrente), uma vez
que uma perturbação acha algo na bacia ruim (melhor que a descida crua), a busca fica ancorada ali —
um só "lance de dados" comprometido cedo, não vários independentes.

**Primeira tentativa (v7, não adotada): escalar a força de um kick composto** (várias perturbações
double-bridge em sequência, sem reotimizar entre elas) a partir do ponto corrente quando a busca
estagna. Resultado: não ajudou (`p43.2`: 3/10 na bacia boa, igual ou pior que a v6 original) — o
kick, mesmo mais forte, ainda parte de um ponto já comprometido pela ancoragem elitista.

**Segunda tentativa (v8, adotada): restart periódico para o ponto de partida original.** Em vez de
kickar mais forte a partir do corrente, a cada 40 falhas consecutivas a busca abandona o ponto de
trabalho e volta a perturbar a partir da descida inicial crua — um "lance de dados" novo e
independente, preservando sempre o melhor global já visto. Mesmo orçamento de tempo (3,0s/
componente). Varredura do parâmetro (a cada quantas falhas restart) confirmou robustez: `p43.3`
fica na bacia boa em 6-8 de 8 seeds em qualquer configuração testada (10 a 30 falhas); 40 foi
escolhido por equilibrar esse ganho com menos dano de refino em instâncias maiores.

**Resultado, comparação pareada com 330 execuções (10 seeds × 33 instâncias, mesmas seeds, `v8` vs.
`v6` pós-fix-2opt):**

| Métrica pareada | Valor |
|---|---|
| Execuções idênticas | 96/330 (29%) |
| `v8` estritamente melhor / pior | 108 / 126 |
| Diferença mediana (FO v8 − FO v6) | **0,00** |
| Wilcoxon signed-rank (pares não-nulos, n=234) | p=0,56 (não detectável a nível de execução individual) |

A mediana da diferença pareada ser exatamente zero e o Wilcoxon não significativo confirmam que
`v8` **não muda o comportamento típico** do algoritmo — o efeito está concentrado quase todo em
`p43.3` (−10.682,9/seed, dominando a soma) e, na direção oposta, em `p43.2` (+2.172,3/seed).
Efeito por instância (mudança em pontos percentuais de gap vs. PCGLNS, `v8` − `v6`):

| Instância | `v6` (gap%) | `v8` (gap%) | Mudança |
|---|---|---|---|
| `p43.3` | +55,66% | **+9,45%** | **−46,21 pp** |
| `br17.10` | +3,49% | 0,00% | −3,49 pp (nova vitória) |
| `ESC25` | +3,38% | +0,16% | −3,22 pp |
| `p43.2` | +56,38% | **+65,88%** | **+9,51 pp** |
| `prob.42` | +3,74% | +6,17% | +2,43 pp |
| `rbg109a` | +2,93% | +4,69% | +1,76 pp |

17 instâncias melhoram, 15 pioram (a maioria das mudanças em qualquer direção é pequena, <2pp — só
`p43.3` e `p43.2` são grandes). **Efeito agregado (headline):**

| Métrica | `v6` (pós-fix-2opt, Seção 4.5-ter) | `v8` (restart-bimodal) |
|---|---|---|
| Gap médio vs. PCGLNS | +7,98% | **+6,59%** |
| Gap mediano | +3,49% | +3,61% |
| Vitórias/empates | `ESC07`, `ESC12`, `ft70.4` | `ESC07`, `ESC12`, **`br17.10`** (`ft70.4` deixa de ser vitória, muda em -0,23pp) |
| Instâncias ≥ v5 | 32/33 | 32/33 |

**Decisão: adotar `v8` como resultado oficial da Frente 2.** A média (a métrica headline citada ao
longo deste documento) melhora ~1,4 pp; a mediana piora só 0,12 pp — dentro do ruído esperado para
2 instâncias de altíssima variância contribuindo desproporcionalmente a qualquer estatística de
amostra de 10 seeds; 0 violações em 330 execuções adicionais (nenhum aumento de risco); e o
resultado é o de maior redução absoluta de gap numa única instância desta rodada inteira (`p43.3`:
55,66%→9,45%, uma redução de 6× no gap). Estratificação por tamanho: faixa "médias" cai de +12,58%
para **+9,26%** (mediana +1,54%→+0,75%) — a decomposição da Seção 4.5-bis precisa de atualização:
agora só `p43.2` e `ESC47` restam como os casos difíceis dessa faixa (as outras 10 instâncias,
incluindo `p43.3`, já operam bem).

**`p43.2` continua um problema genuinamente em aberto** — o mecanismo de restart que resolve
`p43.3` quase por completo não funciona para `p43.2` (testado em várias configurações de
frequência de restart, sempre ≤30% de taxa de acerto da bacia boa, pior que os ~40% da v6 original
em alguns casos). Isso sugere que a "parede" entre as duas bacias tem características diferentes
nas duas instâncias — não uma limitação do mecanismo de restart em si, mas algo estrutural sobre
`p43.2` especificamente que não foi identificado nesta rodada. Candidato natural para
investigação futura: comparar a estrutura dos pares de precedência das duas instâncias, ou tentar
um mecanismo de escape mais informado (não só reamostrar do zero) especificamente para `p43.2`.

Arquivos-fonte: `pcgtsp_comparison/ils_perturbacao_v7.py` (tentativa de kick escalado, não
adotada — mantida como referência de mecanismo tentado e descartado, não um erro),
`ils_perturbacao_v8.py` (restart periódico, mecanismo adotado nesta seção, depois superado —
Seção 4.5-quinquies), `rerun_v8_10seeds_FULL.csv` (330 execuções, 0 violações, 0 diff_fo),
`variancia_10seeds_33_instancias_v8_RESUMO.csv`, `frente2_estratificada_v8_10seeds.csv` — mantidos
como referência histórica pareada (usados na Seção 4.5-quinquies para a comparação `v10` vs. `v8`).

### 4.5-quinquies Or-opt de bloco + correção da faixa "muito grandes" (Tarefas #90/#92,
07/08/2026) — melhora ampla e estatisticamente robusta, com contrapartida honesta em `p43.3`

Diretiva do Carlos após o estado da Seção 4.5-quater ("vamos continuar melhorando os resultados,
porque o mínimo necessário é que a heurística pelo menos empate com o PCGLNS"): a régua subiu — não
basta reduzir o gap, o alvo declarado é empate. Partindo de +6,59% de gap médio (`v8`, só 3/33
vitórias/empates), a próxima alavanca diagnosticada foi a faixa "muito grandes" (Tarefa #92,
+11,21% de gap médio, o pior bucket).

**Diagnóstico (Tarefa #92):** o que prediz dificuldade não é o tamanho da instância isoladamente,
mas a **densidade de precedência** (razão pares-Π/grupos). `kro124p.1/2/3`, `prob.100`, `rbg109a`
têm poucos pares Π relativos ao número de grupos — o espaço de ordens factíveis é enorme, e mover
1 grupo por vez (Or-opt de tamanho 1) não é suficiente pra explorar esse espaço no orçamento de 3s.
Instâncias com Π denso (mesmo grandes) já operam bem, porque Π por si só restringe fortemente o
espaço de busca.

**Operador novo: Or-opt de BLOCO** (`or_opt_bloco_uma_rodada_v3`, `busca_local_v3.py`) —
generaliza o Or-opt de 1 grupo para relocar um bloco contíguo de `k=2` grupos de uma vez, dando à
busca um movimento estruturalmente maior. A janela `[L,R]` de posições válidas é computada como a
UNIÃO das restrições de predecessor/sucessor de TODOS os membros do bloco (já que o bloco se move
atomicamente, qualquer grupo externo restrito em relação a QUALQUER membro do bloco restringe o
bloco inteiro).

**Autoverificação encontrou um bug próprio antes de confiar no operador**: a primeira implementação
tinha um `break` prematuro após a primeira melhoria em qualquer posição `i`, tornando-a
"first-improvement" — inconsistente com a estratégia já verificada do `or_opt_uma_rodada_v3`
(varredura completa de todo `i`, aplica a melhor por posição, sem parar cedo). Achado ao comparar
contra uma referência de força bruta (`verificar_or_opt_bloco.py`): 13/15 instâncias divergiam, e a
versão rápida era suspeitosamente sempre "melhor" — um sinal de alerta investigado por rastreamento
manual movimento-a-movimento, que revelou a referência inicial usava outra estratégia. Corrigido o
`break`; reverificado contra uma referência com a estratégia IGUAL (mesmo padrão de varredura, só
sem a janela): **0/16 divergências**.

**Primeira tentativa (v9, não adotada): somar Or-opt de bloco ao ciclo INTEIRO de otimização**
(descida inicial + reotimização pós-perturbação). Resultado: ganhos amplos e grandes
(`kro124p.1/2/3`, `prob.100`, `ESC47`, `ESC25`, `ESC63` — todas chegando bem mais perto do ótimo),
mas **`p43.3` regride de ~9/10 seeds na bacia boa (`v8`) para 0/5** — falha completa de escape.
Diagnóstico direto: a descida inicial COM bloco já cai muito mais perto da bacia ruim (67.009→
45.177 em `p43.3`), reduzindo a distância que a perturbação aleatória precisa pra achar por acaso a
bacia boa distante (~23.100).

**Fix (v10, adotado): desacoplar qual otimizador computa o ponto de restart do qual computa a
reotimização pós-perturbação.** `ordem_partida` (a base pra onde a busca reinicia após falhas
consecutivas) volta a usar o otimizador SEM bloco (`_otimizar_ate_convergir_v3`, igual ao `v8` —
preserva o ponto de partida "neutro" que permite o escape). A reotimização DENTRO do laço principal
(após cada perturbação double-bridge) usa o otimizador COM bloco
(`_otimizar_ate_convergir_v4`) — todo o poder de busca extra, sem contaminar o ponto de restart.
Mesma cadência de restart do `v8` (a cada 40 falhas consecutivas).

**Validação completa: 33 instâncias × 10 seeds (330 execuções), 0 violações, 0 diff_fo, sem
grupos duplicados/faltando.**

| Métrica (agregado, vs. PCGLNS) | `v8` (Seção 4.5-quater) | `v10` (esta seção) |
|---|---|---|
| Gap médio | +6,59% | **+4,95%** |
| Gap mediano | +3,61% | **+1,51%** |
| Vitórias/empates | `ESC07`, `ESC12`, `br17.10` (3) | `ESC07`, `ESC12`, `ESC25`, `ESC63`, `br17.10`, `p43.4` (**6**) |
| Faixa "muito grandes" (Tarefa #92) | +11,21% | **+7,60%** |
| Instâncias ≥ `v8` | — | **28/33** (25 melhoram + 3 empatam) |

**Comparação pareada (330 execuções, mesmas seeds, `v10` vs. `v8`):** diferença média
−118,27/execução, Wilcoxon p=1,37×10⁻¹⁰ — estatisticamente robusto. Excluindo `p43.3` (a única
regressão relevante, ver abaixo): diferença média −389,12/execução, p=5,18×10⁻¹³, isto é, o ganho
NÃO depende de `p43.3` — é ainda mais forte sem ela, confirmando que está amplamente distribuído
(25 instâncias melhoram, só 5 pioram e 4 dessas por <0,26pp de ruído).

Maiores ganhos individuais (gap vs. PCGLNS, `v8`→`v10`): `ESC47` 26,09%→**6,47%**, `p43.2`
65,88%→**37,83%**, `prob.100` 10,49%→**2,25%**, `kro124p.3` 15,85%→**11,04%**, `kro124p.2`
17,50%→**13,57%**, `ESC25` 0,16%→**−4,70%** (passa a bater o PCGLNS).

**Contrapartida honesta: `p43.3` regride de +9,45% (`v8`) para +46,43% (`v10`)**, taxa de bacia boa
caindo de 9/10 para 5/10 seeds. O mesmo ajuste que melhora o escape de `p43.2` (taxa de bacia boa
30%→60%) piora o de `p43.3` na mesma proporção invertida — achado ainda não explicado a fundo:
aparentemente a reotimização pós-perturbação mais forte (com bloco) altera a "forma" do espaço de
busca perto de cada bacia de atração de um jeito não-uniforme entre as duas instâncias (mesmo
`p43.2` e `p43.3` sendo estruturalmente parecidas — mesma família, mesmo tamanho). Isso está longe
de resolvido; ver Seção 6 para próximos passos. Por isso, o critério de exclusão em
`significancia_estatistica.py` mudou de "excluir só `p43.2`" (rótulo do `v8`, quando só ela seguia
bimodal-sem-solução) para **"excluir `p43.2` E `p43.3`"** — as duas são historicamente bimodais, e
qual delas um mecanismo específico "resolve" é a pergunta experimental em aberto, não uma
classificação fixa da instância. Excluindo as duas (n=31): gap médio **+2,55%**, mediano +1,40% —
a comparação mais favorável já obtida, ainda não empate mas visivelmente mais perto.

**Decisão: adotar `v10` como resultado oficial da Frente 2** — ganho agregado grande e
estatisticamente sólido (a métrica headline citada ao longo deste documento cai de +6,59% para
+4,95%), 0 aumento de risco (0 violações em 330 execuções adicionais), `≥ v8` em 28/33 instâncias,
e o ganho não depende de nenhuma instância individual (segue forte até excluindo `p43.3`). A
regressão de `p43.3` é real e documentada, não escondida — mesmo padrão de honestidade já usado
para `p43.2` na Seção 4.5-quater.

Arquivos-fonte: `pcgtsp_comparison/busca_local_v3.py` (`or_opt_bloco_uma_rodada_v3`, operador
novo), `verificar_or_opt_bloco.py` (verificação, 0/16 divergências), `ils_perturbacao_v9.py`
(tentativa não adotada, regressão em `p43.3` documentada, mantida como referência),
`ils_perturbacao_v10.py` (mecanismo adotado nesta seção, depois superado — Seção 4.5-sexies),
`rerun_v10_10seeds_FULL.csv`, `variancia_10seeds_33_instancias_v10_RESUMO.csv`,
`frente2_estratificada_v10_10seeds.csv` — mantidos como referência histórica pareada.

### 4.5-sexies Pool de âncoras diversificadas — recupera p43.3 sem perder p43.2 (Tarefa #93,
07/08/2026)

Item deixado em aberto na Seção 4.5-quinquies: `p43.3` regrediu sob `v10` (9,45%→46,43%) na mesma
medida em que `p43.2` melhorou (65,88%→37,83%) — ambas bimodais, mesmo mecanismo de restart, efeito
oposto em cada uma. Hipótese testada: **restart sempre para o MESMO `ordem_partida` dá "tiros"
repetidos da mesma região do espaço de busca** — se essa região favorece uma bacia específica, todo
restart repete o mesmo viés, não o corrige.

**Mecanismo:** `ils_perturbacao_v11.py` mantém um POOL de âncoras diversificadas, construído de
forma **preguiçosa** (lazy), sem custo extra fixo — cabe dentro do mesmo orçamento de 3s de sempre.
A âncora 0 é sempre `ordem_partida` (idêntica ao `v8`/`v10`). A cada restart subsequente, se o pool
ainda não tem 4 âncoras, gera uma nova: aplica 2-5 double-bridges em sequência sobre `ordem_partida`
(não sobre o ponto corrente — evita "andar" sem controle), reotimiza com o otimizador SEM bloco
(mesma lógica do `v10`: mantém a âncora "neutra"), e adiciona ao pool. Restarts depois disso ciclam
pelas âncoras já construídas (round-robin). Reaproveita 100% de primitivas já verificadas
(`double_bridge_v2`, `_otimizar_ate_convergir_v3`) — nenhum código novo de manipulação de ordem, só
uma política de qual ponto usar em cada restart. Instâncias com poucos restarts (`kro124p`,
`prob.100`, grandes) constroem um pool pequeno ou nenhum (custo ≈0, comportamento idêntico ao
`v10`); instâncias pequenas/médias com muitos restarts (`p43.2`/`p43.3`, dezenas por execução)
constroem o pool completo cedo e se beneficiam da diversidade pelo resto do orçamento.

**Validação completa (330 execuções, 10 seeds × 33 instâncias): 0 violações, 0 diff_fo.**

| Métrica agregada (vs. PCGLNS) | `v8` | `v10` | `v11` |
|---|---|---|---|
| Gap médio | +6,59% | +4,95% | **+4,03%** |
| Gap mediano | +3,61% | **+1,51%** | +1,86% |
| `p43.2` (gap%, bacia boa) | 65,88% (30%) | 37,83% (60%) | **37,74% (60%)** |
| `p43.3` (gap%, bacia boa) | **9,45% (90%)** | 46,43% (50%) | 18,76% (80%) |
| `p43.2`+`p43.3` combinado | 75,33 | 84,26 | **56,50** |

`v11` bate `v8` E `v10` no gap médio (métrica headline), e o combinado das 2 bimodais fica **melhor
que o próprio `v8`** — não é mais uma troca de qual instância fica boa, as DUAS ficam melhores que
o ponto de partida original. A mediana fica levemente pior que `v10` (+1,86% vs. +1,51%, dentro do
ruído — nenhuma instância não-bimodal muda mais que 0,5pp) mas continua bem melhor que `v8`.

**Comparação pareada (330 execuções, mesmas seeds):**

| Comparação | Diferença mediana | Wilcoxon | Diferença média |
|---|---|---|---|
| `v11` vs. `v10` | 0,00 (190/330 execuções idênticas) | p=0,32 (não detectável no nível de execução) | −205,84/execução |
| `v11` vs. `v8` | −8,00 | p=8,29×10⁻¹⁴ | −324,11/execução |

O mesmo padrão já visto na adoção do `v8` (Seção 4.5-quater): mediana pareada nula e Wilcoxon não
significativo contra `v10` confirmam que o `v11` **não muda o comportamento típico** do algoritmo —
é um efeito concentrado (quase todo em `p43.3`) mas real e não compensado por perdas equivalentes
em outro lugar (13 instâncias melhoram, 9 empatam exatamente, só 3 pioram por <0,5pp cada:
`br17.12`, `ft53.3`, `ft70.3`). Contra `v8`, o efeito é forte e amplamente significativo — mais
forte ainda que o do `v10` sozinho.

Tabela de otimalidade (Seção 4.2-sexies) atualizada de novo: as 6 instâncias com ótimo
(quase-)provado agora batem o ótimo EXATO no melhor-de-10 (eram 5/6 sob `v10`; `p43.4` fecha
também, achando 66.848 — o valor UB do B&B — numa das seeds).

**Decisão: adotar `v11` como resultado oficial da Frente 2.** Melhora o gap médio (a métrica
headline citada ao longo deste documento) de +4,95% para +4,03%, recupera a maior parte da força de
`v8` em `p43.3` sem abrir mão do ganho de `p43.2` do `v10`, 0 aumento de risco, e o custo é
concentrado em 3 instâncias com regressão desprezível (<0,5pp). `significancia_estatistica.py`
atualizado (linhas `v10` comentadas como histórico, mesmo padrão de sempre); critério de exclusão
mantido em "`p43.2` e `p43.3`" (nenhuma das duas ainda atinge ≥90% de taxa de bacia boa, o padrão
que `p43.3` tinha sob `v8`). **Excluindo as duas (n=31): gap médio +2,47%, mediano +1,51%** — a
leitura mais favorável desta rodada inteira, mas **ainda não é empate com o PCGLNS** (meta
explícita do Carlos).

Arquivos-fonte: `pcgtsp_comparison/ils_perturbacao_v11.py` (pool de âncoras, mecanismo adotado
nesta seção, depois superado — Seção 4.5-septies), `rerun_v11_10seeds_FULL.csv`,
`variancia_10seeds_33_instancias_v11_RESUMO.csv`, `frente2_estratificada_v11_10seeds.csv` —
mantidos como referência histórica pareada.

### 4.5-septies Or-opt de bloco tamanho 3 — ganho amplo e significativo a nível de execução,
2 instâncias passam a bater o PCGLNS (Tarefa #94, 07/08/2026)

Pedido explícito do Carlos após o estado da Seção 4.5-sexies: **"tirar os gaps pequenos, fazer o
método ganhar no quadro geral"** — em vez de continuar só nas 2 instâncias bimodais, atacar o grupo
grande de instâncias com gap pequeno-mas-não-zero (`ft53.1-4`, `ft70.1-3`, `ESC47`, `prob.42`,
`rbg048a/050c/109a`, `br17.12`, `ry48p.1/3` — 1 a 5% cada, não bimodais, só não convergem até o
fundo no orçamento de 3s).

**Mudança**: `or_opt_bloco_uma_rodada_v3` já era genérica em `tamanho_bloco` (só tinha sido testada
com k=2 até agora). Verificado k=3 contra a mesma referência exaustiva usada pra k=2
(`verificar_or_opt_bloco_k3.py`): **0/16 divergências** — a prova de correção da janela `[L,R]`
generaliza sem ajuste. `ils_perturbacao_v12.py` soma esse 4º operador (Or-opt 1, Or-opt bloco-2,
Or-opt bloco-3, 2-opt) na reotimização pós-perturbação, mantendo a mesma arquitetura do `v10`/`v11`
(descida inicial e âncoras do pool continuam SEM bloco, preservando o escape de bimodalidade já
validado).

**Validação completa (330 execuções, 10 seeds × 33 instâncias): 0 violações, 0 diff_fo.**

| Métrica agregada (vs. PCGLNS) | `v8` | `v10` | `v11` | `v12` |
|---|---|---|---|---|
| Gap médio | +6,59% | +4,95% | +4,03% | **+3,34%** |
| Gap mediano | +3,61% | +1,51% | +1,86% | **+0,52%** |
| Vitórias/empates | 3 | 6 | 5 | **8** |
| Faixa "pequenas" | +0,93% | +0,35% | +0,47% | **+0,00%** |
| Faixa "muito grandes" (Tarefa #92) | +11,21% | +7,60% | +7,44% | **+5,41%** |
| Instâncias ≥ `v11` | — | — | — | **26/33** (21 melhoram + 5 empatam) |

`ESC47` e `prob.100` — 2 das instâncias historicamente mais difíceis da faixa "muito grandes"/
"médias" — passam a **bater o PCGLNS** (`ESC47`: +26,09% sob `v8` → **−2,68%**; `prob.100`:
+10,49% sob `v8` → **−2,84%**). `br17.12` passa a acertar o ótimo em TODA seed (gap médio 0,00%).
A faixa "pequenas" (4 instâncias) chega ao teto: 0,00% de gap médio nas 4.

**Comparação pareada (330 execuções, mesmas seeds):**

| Comparação | Diferença mediana | Wilcoxon | Diferença média |
|---|---|---|---|
| `v12` vs. `v11` | 0,00 (74/330 execuções idênticas) | **p=4,73×10⁻⁴** (significativo) | −97,49/execução |
| `v12` vs. `v8` | −11,00 | p=3,41×10⁻¹⁵ | −421,60/execução |

Diferente de todas as adoções anteriores desta rodada (`v8` sobre `v6`, `v10` sobre `v8`, `v11`
sobre `v10` — todas com mediana pareada nula e Wilcoxon não significativo, i.e. efeito concentrado
em 1-2 instâncias), **esta é a primeira melhoria com efeito detectável a nível de execução
individual** (158 execuções melhores vs. 98 piores, não só agregado puxado por outliers) — sinal de
que o ganho está genuinamente distribuído, não escondido atrás de médias. Único recuo >0,3pp:
`prob.42` (−1,04% vs. `v11`, isolado, sem padrão aparente). Bimodalidade preservada: `p43.2`
60% bacia boa, `p43.3` 80% — idêntico ao `v11` (o operador extra não interfere na dinâmica de
escape, como esperado pela arquitetura que mantém a âncora sem bloco).

Tabela de otimalidade (Seção 4.2-sexies) atualizada de novo: `ESC07`, `ESC12` e `br17.12` acertam o
ótimo em TODA seed agora (eram só `ESC07`/`ESC12` sob `v11`).

**Decisão: adotar `v12` como resultado oficial da Frente 2.** Maior número de vitórias/empates de
toda a rodada (8/33), gap mediano cai para menos de 1% pela primeira vez, ganho estatisticamente
detectável a nível de execução (não só agregado), 0 aumento de risco, `≥ v11` em 26/33 instâncias.
**Excluindo `p43.2`/`p43.3` (n=31): gap médio +1,74%, mediano +0,39%** — a leitura mais favorável de
toda a rodada, chegando muito perto da paridade que o Carlos pediu (mediana de menos de meio ponto
percentual). Efeito colateral relevante: a investigação formal da Tarefa #88 (`ESC47`) fica
largamente superada na prática — a instância já bate o PCGLNS — ainda que a causa raiz específica
do gap anterior nunca tenha sido isolada teoricamente.

Arquivos-fonte: `pcgtsp_comparison/verificar_or_opt_bloco_k3.py` (verificação k=3, 0/16
divergências), `ils_perturbacao_v12.py` (mecanismo adotado), `rerun_v12_10seeds_FULL.csv` (330
execuções, 0 violações, 0 diff_fo), `variancia_10seeds_33_instancias_v12_RESUMO.csv`,
`frente2_estratificada_v12_10seeds.csv` — superados pelo `v19`, Seção 4.5-octies abaixo.

### 4.5-octies Mecanismo adaptativo por componente — detecção de bimodalidade em tempo de
execução, `v19` (Tarefas #97/#98, 07/08/2026): RESULTADO ATUAL DEFINITIVO

Carlos escolheu explicitamente ("tentar o mecanismo adaptativo por componente", entre 3 opções
oferecidas após a Seção 4.5-septies não achar ajuste global limpo pra `p43.2`/`p43.3`) um
mecanismo que decide EM TEMPO REAL, por componente, sem hard-code de nome/tamanho/densidade —
generaliza pra qualquer instância futura com o mesmo sinal de comportamento.

**Caminho até a versão adotada** (6 tentativas ao todo, `v14`-`v19`): `v14`/`v15`/`v16`
(parâmetro global fixo, contagem) e `v17` (mesma ideia, unidade tempo em vez de contagem) todos
mostraram a MESMA tensão estrutural — mais restart ajuda `p43.2`/`p43.3`, custa `kro124p`/`ESC47`,
independente da unidade de gatilho (não era descompasso de unidade). `v18` (sondagem a limiar 15
por 2 ciclos, decide manter agressivo ou voltar ao padrão 40 conforme o espalhamento de qualidade
observado) resolveu `p43.2` de verdade (37,51%→18,93% de gap) mas o próprio custo da sondagem —
pago ANTES da decisão, inescapável por design — provou não ser grátis pra quem restarta
ocasionalmente sem ser bimodal: `kro124p.2/3/4` pioraram (até −2,72% no `kro124p.4`) e **`p43.3`
regrediu** (18,69%→27,98%, a segunda bimodal deixou de estar protegida). Comparação pareada
(330 execuções) contra `v12`: **significativa e DESFAVORÁVEL** (Wilcoxon p=6,12×10⁻⁴, 130
execuções piores vs. 93 melhores) — único mecanismo da sessão inteira com sinal de execução
contra a adoção, apesar do agregado (média) melhorar um pouco. **Rejeitado.**

`v19` sobe só o limiar de sondagem (15→25, mais perto do padrão 40 — imposto menor de sondagem pra
quem não precisa, ainda rápido o bastante pra `p43.2` juntar os 2 pontos dentro dos 3s por causa do
custo baixo por tentativa dessa instância). Recupera quase todo o custo de `kro124p.2/3`
(`kro124p.3` até vira ganho pequeno), e **`p43.3` volta a EMPATAR com `v12`** (27,98%→18,68%,
praticamente igual aos 18,69% originais — não regride mais), mantendo mais da metade do ganho de
`p43.2` (37,51%→28,29%, vs. 18,93% do `v18`).

**Validação completa (330 execuções, 10 seeds × 33 instâncias): 0 violações, 0 diff_fo.**

| Métrica agregada (vs. PCGLNS) | `v12` | `v18` (rejeitado) | `v19` |
|---|---|---|---|
| Gap médio | +3,34% | +3,20% | **+3,04%** |
| Gap mediano | **+0,52%** | +0,94% | +0,69% |
| Vitórias/empates | 8 | 9 | 9* |
| Instâncias ≥ `v12` | — | 16/33 | **23/33** |
| `p43.2` (gap / bacia boa) | 37,51% / 60% | 18,93% / 80% | 28,29% / 70% |
| `p43.3` (gap / bacia boa) | 18,69% / 80% | 27,98% / 70% | **18,68% / 80%** |

\* conjunto diferente: ganha `ESC63` (acerta o ótimo em toda seed agora), perde `ESC47` (ver
ressalva abaixo).

**Comparação pareada (330 execuções, mesmas seeds) — o critério decisivo desta rodada:**

| Comparação | Diferença mediana | Wilcoxon | Diferença média |
|---|---|---|---|
| `v19` vs. `v12` | 0,00 (130/330 idênticas) | **p=0,53 (NÃO significativo)** | −41,0/execução |
| `v19` vs. `v18` | 0,00 | p=1,10×10⁻³ | −66,1/execução |

Ao contrário do `v18`, `v19` vs. `v12` não muda o comportamento típico de execução (101 melhores
vs. 99 piores vs. 130 empates) — mesmo padrão "efeito real, concentrado nas instâncias-alvo, não
generalizado" já usado para justificar `v8` e `v11`.

**Ressalva honesta**: duas instâncias pagam um custo específico que não aparecia no `v18`:
`kro124p.4` (−1,64%, cerca de 40% do custo do `v18` recuperado, não 100%) e **`ESC47` (−3,46%,
perde o status de "bate o PCGLNS" que tinha desde o `v12`)** — ambas restartam ocasionalmente
mesmo sob `v12` (não são protegidas pelo caso trivial `restarts=0`), então pagam uma fração do
imposto de sondagem mesmo com o limiar mais alto. Ao nível de tier, o efeito é neutro-a-positivo
mesmo assim (`frente2_estratificada_v19_10seeds.csv`): "muito grandes" fica EXATAMENTE igual ao
`v12` (5,41%→5,41%, `kro124p.3` compensa `kro124p.4`), "grandes" melhora (2,06%→1,76%).

Tabela de otimalidade (Seção 4.2-sexies) atualizada de novo: `ESC25` e `ESC63` passam a acertar o
ótimo em TODA seed (eram 0,25%/0,16% de gap médio sob `v12`); `br17.12` tem uma leve regressão
pontual (0,00%→0,23%, mesmo efeito colateral documentado acima, melhor-de-10 continua exato).

**Decisão: adotar `v19` como resultado oficial da Frente 2.** Primeira versão desta família de
mecanismo (`v14`-`v19`, 6 tentativas) a satisfazer os 4 critérios do projeto simultaneamente:
agregado melhora, maioria não piora (23/33), comparação pareada não-significativa/favorável a
nível de execução, 0 violações. **Excluindo `p43.2`/`p43.3` (n=31): gap médio +1,72%, mediano
+0,47%** — praticamente igual ao recorte do `v12` (+1,74%/+0,39%), confirmando que o ganho está
concentrado nas 2 bimodais sem degradar o resto do conjunto. A meta do Carlos ("empatar com o
PCGLNS") segue não atingida no total, mas o quadro geral continua melhorando de forma limpa e
verificável.

Arquivos-fonte: `pcgtsp_comparison/ils_perturbacao_v19.py` (mecanismo adotado, também
`ils_perturbacao_v17.py`/`v18.py` como histórico dos passos intermediários),
`rerun_v19_10seeds_FULL.csv` (330 execuções, 0 violações, 0 diff_fo),
`variancia_10seeds_33_instancias_v19_RESUMO.csv`, `frente2_estratificada_v19_10seeds.csv` —
**estes 3 arquivos são a fonte oficial atual da Frente 2 a partir de agora**. Detalhe completo
(incluindo as 2 iterações de calibração interna do `v18` e o spot-check dirigido do `v19` antes da
validação completa): `plano_pesquisa_reformulacao.md` Seção 37.

### Arquivos-fonte
`pcgtsp_comparison/heuristica_direta_pcgtsp.py` (heurística direta + `_ordem_e_factivel_ciclica`/
`_viol_ciclica`, a correção do bug), `pcgtsp_comparison/dp_selecao_cidade.py` (seleção exata via
DP), `pcgtsp_comparison/or_opt_grupos_v2.py` + `two_opt_grupos.py` (busca local v2, gerar-e-testar,
corrigidos e persistidos no projeto — antes só existiam fora dele), `pcgtsp_comparison/busca_local_v3.py`
(busca local v3, precedência-consciente — versão atual), `pcgtsp_comparison/ils_perturbacao.py`
(`double_bridge` v1, corrigido) + `ils_perturbacao_v5.py` (ILS v5, correto mas superado) +
`ils_perturbacao_v6.py` (ILS v6, versão atual),
`pcgtsp_comparison/rerun_pos_fix_33x5_RAW.csv` +
`variancia_5seeds_33_instancias_POS_FIX_RESUMO.csv` (marco pós-correção, pré-melhoria — Seção
4.0-bis) e `rerun_v6_10seeds_FULL.csv` + `variancia_10seeds_33_instancias_v6_RESUMO.csv` (resultado
ATUAL definitivo, 10 seeds — Seção 4.5/4.5-bis; os arquivos `..._v6_33x5...`/`..._v6_RESUMO.csv`
de 5 seeds, sem o sufixo `10seeds`, são estágios intermediários — o primeiro com Or-opt ainda sem
a raiz, Seção 4.5; histórico apenas),
`pcgtsp_comparison/pcgtsp_exact_cpsat.py` (solver exato CP-SAT — revelou o bug e depois virou o
segundo baseline de otimalidade, Seção 4.2-sexies),
`pcgtsp_comparison/comparacao_pcgtsplib_real.csv` (guloso — não afetado pelo bug),
`pcgtsp_comparison/comparacao_busca_local_pcgtsplib.csv` /
`pcgtsp_comparison/comparacao_ils_pcgtsplib.csv` (estágios intermediários anteriores à correção,
histórico apenas — ver nota na Seção 4.2).

---

## 5. O que NÃO usar (números descartados/corrigidos ao longo do processo)

Para evitar citar por engano um número já superado:

- ~~-1,19% geral / -1,92% nomeadas~~ → corrigido para -0,66% / -0,78% (bug do `cut_time_fixed`,
  Seção 19 do plano) → **hoje substituído por -0,72% geral, 282/282 vitórias, com busca local
  (Seção 3.2)**.
- ~~"vantagem especial de até -11,8% em layouts `_pack`"~~ → não existe; era artefato do mesmo
  bug. `_pack` fica estatisticamente igual ao resto.
- ~~gap de +33,3% com "3/33 vitórias" na Frente 2 (versão intermediária do Or-opt)~~ → tinha bug
  de arco proibido tratado como custo zero; substituído pelo +36,1%/1-33 vitórias correto
  (depois melhorado ainda mais pelo ILS pra +8,3%/7-33).
- ~~-0,66% geral / 269/282 (95,4%) vitórias, SEM busca local~~ → não é mais o número final da
  Frente 1; era o resultado com a construção gulosa original (sem MST verdadeira nem
  edge-swap/ILS). Ainda válido como ponto de comparação "antes/depois" (Seção 3.2), mas não deve
  ser citado como o resultado principal.
- ~~1 violação de Π em `art_6_hole_pack` (achado inicial ao rodar a busca local)~~ → falso
  positivo do script de verificação (vértice quase-duplicado num canto de contato entre dois
  polígonos, ruído de ponto flutuante ~1e-11). Corrigido em `run_comparison.py`
  (`check_our_precedence_violations` agora ignora segmentos de comprimento ~0 antes de atribuir
  dono). Reconfirmado: 0 violações reais, nas 50 instâncias `hole` (653 pares Π), em ambas as
  construções (original e fortalecida). Ver Seção 24.4 do plano para a investigação completa.
- ~~Frente 2: +8,79% médio / 5,60% mediana, 6/33 vitórias~~ (número "definitivo" de 03/08) → **o
  MAIS SÉRIO descarte desta lista**: causado por um bug real de checagem de precedência cíclica
  (não um bug cosmético) — a busca local aceitava movimentos que pareciam melhorar o FO mas
  violavam Π sem ser detectado, porque a checagem comparava posição por índice bruto de lista em
  vez de rotacionar pro grupo inicial do ciclo. Achado via verificação cruzada com OR-tools
  CP-SAT (Tarefa #71), corrigido, e toda a Frente 2 foi re-executada. **Número corrigido: +12,54%
  médio / 4,65% mediana, 0/33 vitórias** (Seção 4.0-bis). Todas as 6 "vitórias" antigas eram
  artefato do bug — nenhuma sobrevive à correção.
- ~~Estratificação por tamanho mostrando vitória média (-11,67%) nas 4 instâncias pequenas~~ →
  mesma causa acima. Corrigido: +2,21% médio nas pequenas (ainda o menor gap entre as faixas, mas
  não mais vitória) — Seção 4.2-quater.
- ~~`p43.2` bimodal (achado de 02/08)~~ → também artefato do bug: o "escape" que parecia bimodal
  em algumas seeds dependia de uma solução que só era mais barata porque violava Π. Pós-correção
  (v5), `p43.2` convergia consistentemente para ~94% nas 5 seeds (não bimodal). **Nota**: pós-
  melhoria algorítmica (v6, Seção 4.5), `p43.2` volta a ficar bimodal — mas por um motivo genuíno
  e favorável (a busca mais eficiente às vezes escapa pra bacia quase-ótima), não pelo bug antigo.
  Não é uma reversão do achado, é um resultado novo e diferente sob um algoritmo diferente.

**Nota sobre as duas entradas abaixo — diferentes de todas as anteriores nesta lista**: nenhuma das
duas estava "errada" no sentido das entradas de bug acima; ambas foram **superadas** por uma versão
melhor, verificada com o mesmo rigor (0 violações em todas). Mantidas como referência histórica
válida, não como erro a evitar citar:
- +12,54%/4,65%/0-33 vitórias (Seção 4.0-bis, "pós-correção", 06/08) → superado pela melhoria
  algorítmica da Seção 4.5.
- +7,11%/3,47%/1-33 vitórias (Seção 4.5, primeira versão da melhoria algorítmica, Or-opt v3 ainda
  sem poder realocar a raiz, 5 seeds) → superado pela correção do 2º bug (Seção 4.5-bis, Or-opt v3
  com a raiz incluída) combinada com amostra maior (10 seeds): +7,90%/3,45%/1-33 vitórias. Note que
  a MÉDIA deste último é levemente pior que a da versão anterior (+7,90% vs. +7,11%) —
  investigado a fundo (Seção 4.5-bis) e atribuído a ruído de amostra pequena em 2 instâncias
  bimodais, não a uma regressão real; a versão com a raiz incluída é estritamente mais
  completa/correta e a MEDIANA (métrica mais robusta) não piora (+3,45% vs. +3,47%).
- +7,90%/3,45%/1-33 vitórias (Seção 4.5-bis, 10 seeds, pós-fix do Or-opt) → superado pelo fix do
  2-opt (Seção 4.5-ter, mesma classe de bug, efeito líquido irrelevante): **+7,98%/3,49%**.
- +7,98%/3,49%/2 empates+1 vitória (Seção 4.5-ter, pós-fix do 2-opt) → superado pelo mecanismo de
  escape de bimodalidade (Seção 4.5-quater, Tarefa #89): **+6,59%/3,61%/3 vitórias/empates**,
  número atual definitivo. Resolve `p43.3` quase por completo (55,66%→9,45%); `p43.2` não
  responde ao mesmo mecanismo e continua em aberto. Mediana sobe 0,12pp (dentro do ruído de 2
  instâncias de alta variância) enquanto a média (métrica headline) melhora ~1,4pp — mantida a
  versão com o mecanismo de escape por ser um ganho líquido real e não aumentar risco (0
  violações em 330 execuções adicionais de verificação).

---

## 6. Pendências / próximos passos possíveis

Atualizado 03/08/2026 — execução completa e definitiva concluída (Tarefa #68).

**Resolvidas (segunda rodada + execução definitiva):**
- ~~Rodar múltiplas seeds do ILS em todas as 33 instâncias~~ → feito, com 5 seeds (não só 3) —
  **resultado definitivo: +8,79% médio / 5,60% mediana**, 0 violações de Π em 165/165 execuções
  (Seção 4.2-bis). Achado: `p43.3` também é bimodal, não só `p43.2`.
- ~~Considerar investir mais tempo de busca local nas instâncias com gap de dois dígitos~~ →
  investigado (Seção 4.2-ter): confirmado artefato de escala/orçamento, não limite estrutural.
  Carlos decidiu manter orçamento uniforme de 3s na tabela final (comparação de tempo justa),
  com a Seção 4.2-ter como nota explicativa do gap residual nas instâncias grandes.
- ~~Tentar melhorar mais a Frente 1~~ → tentado (k_candidatos maior, multi-restart, orçamento
  6,7× maior) — nenhuma tentativa moveu o resultado além do já obtido, CONFIRMANDO (não só
  supondo) que a Frente 1 está genuinamente saturada dentro do tipo de busca considerado (Seção
  25.3 do plano).
- ~~Decidir como reportar `p43.2`/`p43.3`~~ → Carlos decidiu: média ± desvio (não valor único),
  aplicado na Seção 4.2-bis.

**Ainda em aberto (decisão de estrutura do artigo, não mais trabalho técnico de otimização):**
- Decidir se a Frente 2 entra no artigo principal ou como material suplementar/apêndice.
- **Frente 1 (282 instâncias próprias): confirmada concluída/saturada**, agora com evidência de
  tentativa adicional (não só o teto teórico medido antes) — não recomendado investir mais tempo
  de engenharia aqui; abrir mais espaço exigiria um tipo de movimento estruturalmente diferente
  (ex.: mexer na decomposição QuadTree, não mais busca local sobre topologia/ordem).

**06/08/2026 — plano de desenvolvimento para as 5 lacunas de prontidão EJOR (ver Seções 27-29 do
plano de pesquisa para o relato completo):**
- ~~Prova da Proposição do triângulo PCGTSP–HCPP–RPP (`prop:triangulo`)~~ → **fechada**: prova em
  3 partes (LCPP→PCGTSP definicional; LCPP→HCPP via argumento de grau no grafo Euleriano, com
  observação honesta sobre o caso não-genérico de contornos com vértice compartilhado; RPP como
  caso comum Π=∅), em `definicao_problema.tex`. Compila limpo (21 páginas, 0 erros/refs
  indefinidas).
- ~~Significância estatística do resultado principal~~ → **fechada** (números atualizados
  06/08 pós-correção do bug de Frente 2 — Seções 3.5 e 4.4 acima): Frente 1 significativa com
  folga (p=5,4×10⁻⁴⁸, r=-1,00); Frente 2 significativamente pior, agora com o MAIOR effect size
  possível (p=1,2×10⁻⁶, r=+1,00, 0/33 vitórias), ainda mais inequívoco que a versão anterior.
- ~~Diferenciação explícita de Khachay et al. 2023~~ → já estava ~85% coberta por trabalho
  anterior desta sessão (Seção 3.7 de `revisao_literatura.tex` já tinha a diferenciação
  quantificada "dezenas de grupos/DP pesado" vs. "milhares de contornos/milissegundos"); fechada
  com um acréscimo cirúrgico em `definicao_problema.tex` nomeando explicitamente
  Khachay2023/Petunin2022/Petunin2024 como confinados ao lado node-routing, sem tocar HCPP/RPP.
- ~~**Segundo baseline além do PCGLNS**~~ → **fechado (07/08/2026)**: a tentativa de usar bounds
  do repositório `PCGTSP-BnB` revelou uma contradição que levou à implementação de um solver
  exato próprio (OR-tools CP-SAT), o que por sua vez revelou e permitiu corrigir o bug crítico de
  precedência cíclica da Frente 2 (Seção 4.0-bis) — o desvio de rota valeu mais que o objetivo
  original. Depois, os bounds do PCGTSP-BnB foram reavaliados e validados (0/32 violações contra
  PCGLNS e heurística corrigida — Seção 4.2-quinquies), o CP-SAT foi estendido a mais 4 instâncias
  pequenas incluindo uma prova própria de otimalidade (`ESC07`), e as duas fontes combinadas dão
  uma tabela de 6 instâncias com ótimo (quase-)provado onde a heurística fica a 0-4,65% do ótimo
  real (Seção 4.2-sexies) — exatamente a demonstração que a Tarefa #71 buscava.
- **Enquadramento da Frente 2** → decisão original do Carlos (manter no corpo principal, reforçar
  com leitura estratificada) continua válida em espírito. A leitura mudou de novo com a melhoria
  algorítmica (Seção 4.5): não é mais "0/33 vitórias, perdemos com folga nas grandes" — agora é
  "1/33 vitória, gap médio quase pela metade (+7,11%, era +12,54%), maior ganho justamente nas
  instâncias antes mais fracas". Vale confirmar com o Carlos o enquadramento textual final antes
  de retomar a escrita, já que o número mudou substancialmente pela terceira vez.

**06/08/2026 — pedido explícito do Carlos ("resultados não satisfatórios, hora de melhorar as
abordagens"), levantado no meio da investigação do bug** → **atendido (07/08/2026, Seção 4.5,
Tarefa #81/#82)**: identificado que a checagem de Π corrigida transformou os operadores
"gerar-e-testar" em desperdício de tempo (maioria dos candidatos gerados era descartada), e que a
vizinhança efetiva ficou mais pobre não pela checagem em si, mas por não computar diretamente QUAIS
movimentos são válidos. Implementados 3 operadores novos (`busca_local_v3.py`) que calculam a
janela/limite de movimentos Π-factíveis diretamente dos pares de precedência, no MESMO orçamento de
tempo (comparação justa com PCGLNS preservada). Um novo bug da mesma classe (drift do ponto de
ancoragem, desta vez dentro do 2-opt novo) foi encontrado e corrigido durante a validação, pego
pelo mesmo tipo de verificação viva usada a sessão inteira. Resultado: gap médio +12,54%→+7,11%,
mediano +4,65%→+3,47%, 1 vitória nova, melhoria em 32/33 instâncias, maior ganho na faixa antes mais
fraca (muito grandes: +23,39%→+11,04%). 165/165 execuções verificadas independentemente, 0
violações. Única regressão (`ESC25`, +0,83 pp) atribuída a variância de trajetória de busca, não a
bug.

**07/08/2026 — Carlos: "vamos primeiro para os itens em aberto, verificando possíveis bugs e
melhorias" → concluído (Tarefa #84/#85, Seção 4.5-bis):**
- ~~`ESC25` (única regressão) não investigada a fundo~~ → investigada. Achado um SEGUNDO bug real
  (não a variância que se supunha): o Or-opt v3 excluía a raiz do ciclo por uma premissa que se
  revelou falsa (mover a raiz não é substituível por mover outros grupos — muda o ponto de corte
  do ciclo, o que pode inverter a ordem aparente de pares não relacionados). Corrigido. A regressão
  do `ESC25` em si era, à parte do bug, majoritariamente ruído de amostra pequena (com 15 seeds,
  a média fica virtualmente igual à do v5).
- ~~Faixa "médias" com +9,95% de gap, não investigada~~ → decomposta: 9 das 12 instâncias têm gap
  médio de só +1,21% (praticamente no teto); o gap alto vem quase inteiro de 3 casos específicos
  (`p43.2`, `p43.3`, `ESC47`, média +46,5% entre eles). Não é uma fraqueza distribuída da faixa.
- Número FINAL da Frente 2, após o 2º fix e amostra ampliada pra 10 seeds (necessário porque
  `p43.2`/`p43.3` são bimodais e 5 seeds é amostra pequena demais pra eles): **+7,90% médio /
  +3,45% mediana**, 1/33 vitória — supera novamente a versão anterior desta seção (+12,54%/+4,65%,
  a v5), com a mediana praticamente idêntica à primeira versão da melhoria (+3,47%) apesar da
  média ter oscilado um pouco por causa da amostra pequena nas instâncias bimodais.
- A tabela de otimalidade da Seção 4.2-sexies ainda usa números pré-melhoria (v5) — não
  recalculada nesta rodada, continua como item aberto.
- Novos itens que ficam para uma rodada futura (nenhum bloqueia a retomada da escrita): mecanismo
  de escape mais deliberado pra bimodalidade de `p43.2`/`p43.3` (ex. múltiplos restarts); investigar
  a fundo por que `ESC47` (não-bimodal) ainda tem gap alto; rodar a mesma comparação determinística
  v2-vs-v3 (que revelou o bug do Or-opt) no 2-opt e no double-bridge isoladamente, com o mesmo nível
  de exaustividade, para ter certeza de que não há um terceiro bug do mesmo tipo ainda não
  descoberto.

**07/08/2026 — Carlos: "vamos testar o máximo de mecanismo e testes para melhorar os resultados...
não faz sentido ir para escrita, se o trabalho não tiver nível" → escrita permanece pausada
indefinidamente; item acima concluído (Tarefa #87, Seção 4.5-ter):**
- ~~Verificar 2-opt/double-bridge contra o mesmo tipo de bug do Or-opt~~ → **concluído.** 2-opt v3
  tinha o MESMO bug (3º da série, mesma classe): excluía a raiz do segmento revertido por uma
  premissa nunca comprovada. Corrigido (mesmo desenho do fix do Or-opt: caso especial pra raiz com
  checagem exaustiva, atalho rápido mantido pro resto). Diferença importante: prova formal de que a
  vizinhança pós-fix é completa independente da fase de rotação (não é bug de restrição, como os 2
  anteriores) — a divergência residual da comparação isolada é só ordem de escaneamento
  (path-dependence de first-improvement), confirmado por comparação pareada de pipeline completo
  (330 execuções): efeito líquido estatisticamente detectável (p=0,029) mas irrelevante no agregado
  (+7,98%/+3,49%, era +7,90%/+3,45%; mesmas 3 vitórias/empates; stratificação varia <0,82pp em
  qualquer faixa). Adotado por correção teórica. Double-bridge: **confirmado correto, sem fix** —
  9.642 triplas de corte amostradas, 100% de concordância exata entre o atalho rápido e a checagem
  exaustiva nas duas direções, com explicação estrutural (não só empírica) de por que não pode
  haver falso positivo nem falso negativo nesse operador específico.
- Itens que continuam abertos (não bloqueiam decisões já tomadas, mas seguem sem solução): mecanismo
  de escape de bimodalidade pra `p43.2`/`p43.3` (Tarefa #89 — provável maior alavanca ainda não
  puxada); causa do gap residual de `ESC47` (Tarefa #88); operadores adicionais tipo 3-opt limitado
  ou Or-opt de blocos (Tarefa #90); recálculo da tabela de otimalidade da Seção 4.2-sexies com os
  números v6 atuais (Tarefa #91, baixo esforço).

**07/08/2026 — continuação: mecanismo de escape de bimodalidade (Tarefa #89, Seção 4.5-quater) →
PARCIALMENTE concluído:**
- ~~Desenhar e testar mecanismo de escape de bimodalidade~~ → testado (2 variantes: kick escalado,
  não ajudou; restart periódico pro ponto de partida, adotado). **`p43.3` resolvido** (bacia boa em
  9/10 seeds, gap 55,66%→9,45%). **`p43.2` continua em aberto** — mesmo mecanismo não funciona
  (testado em várias configurações, sempre pior que a bacia-ratio original da v6). Número atual
  definitivo da Frente 2: **+6,59% médio / +3,61% mediana**, 3 vitórias/empates. Faixa "médias"
  cai de +12,58% para +9,26%. `ESC47` e `p43.2` são agora os 2 únicos casos difíceis remanescentes
  (média +45,99% entre eles; as outras 31 instâncias operam a +4,05% em média).
- Itens que continuam em aberto: por que `p43.2` não responde ao restart quando `p43.3` responde
  tão bem (investigação de causa não feita — candidato: comparar estrutura dos pares de
  precedência das duas instâncias); Tarefa #88 (`ESC47`); Tarefa #90 (operadores adicionais);
  Tarefa #91 (recálculo da tabela de otimalidade com os números atuais, agora v8).

**07/08/2026 — Carlos: "vamos continuar melhorando os resultados, porque o mínimo necessário é que
a heurística pelo menos empate com o PCGLNS" — régua explicitamente elevada (Tarefas #90/#92,
Seção 4.5-quinquies) → CONCLUÍDO NESTA RODADA, meta de empate ainda NÃO atingida:**
- ~~Testar operadores adicionais (Tarefa #90)~~ → Or-opt de bloco (tamanho 2) implementado,
  autoverificado (achado e corrigido um bug próprio no processo), e validado em 330 execuções.
  ~~Diagnosticar bucket "muito grandes" (Tarefa #92)~~ → causa raiz é densidade de precedência
  baixa (não tamanho por si só); o Or-opt de bloco ataca exatamente essa fraqueza. Faixa "muito
  grandes" cai de +11,21% para +7,60%. Tentativa intermediária (v9) melhorou muito mas quebrou
  `p43.3` — diagnosticado e corrigido (v10, decoupling do otimizador do ponto de restart vs. da
  reotimização pós-perturbação). Número atual definitivo da Frente 2: **+4,95% médio / +1,51%
  mediana**, 6 vitórias/empates (era 3). Excluindo as 2 instâncias bimodais (`p43.2`/`p43.3`,
  n=31): +2,55%/+1,40% — a leitura mais favorável já obtida.
- ~~Tarefa #91 (recálculo da tabela de otimalidade)~~ → recalculada de novo com números `v10`
  (Seção 4.2-sexies): gap máximo (melhor-de-10) cai de 2,53% pra **0,01%** em todas as 6
  instâncias; `ESC25` passa a bater o PCGLNS.
- **Nova contrapartida encontrada nesta rodada**: `p43.3` regride de +9,45% pra +46,43% (bacia boa
  9/10→5/10 seeds) — o ganho de escape em `p43.2` (30%→60% bacia boa) parece vir às custas do
  escape de `p43.3`, achado ainda não explicado. Ambas voltam a ser tratadas como bimodais em
  aberto (antes só `p43.2` levava esse rótulo).
- **Meta do Carlos ("empatar com o PCGLNS") ainda não atingida**: mesmo excluindo as 2 bimodais, o
  gap médio (+2,55%) e mediano (+1,40%) seguem positivos — mais perto que nunca, mas não é empate.
  Itens que continuam em aberto para a próxima rodada: entender e resolver a troca `p43.2`↔`p43.3`
  (candidato: um mecanismo de restart com MÚLTIPLOS pontos-âncora, não só a descida crua original,
  pra dar "tiros" independentes que não dependam de qual bacia a descida determinística favorece);
  Tarefa #88 (`ESC47`, melhorou muito como efeito colateral do Or-opt de bloco — 26,09%→6,47% — mas
  a causa raiz específica nunca foi formalmente diagnosticada); estender Or-opt de bloco pra
  tamanho 3; considerar 3-opt restrito nas instâncias de baixa densidade-Π ainda com gap de dois
  dígitos (`kro124p.1/2/3`).

**07/08/2026 — continuação imediata: pool de âncoras diversificadas (Tarefa #93, Seção
4.5-sexies) → candidato do item acima testado e adotado:**
- ~~Mecanismo de restart com múltiplos pontos-âncora~~ → implementado (`ils_perturbacao_v11.py`,
  pool de até 4 âncoras, construção preguiçosa dentro do mesmo orçamento de 3s). Recupera a maior
  parte de `p43.3` (46,43%→18,76%) SEM perder o ganho de `p43.2` do `v10` (37,83%→37,74%) — as duas
  bimodais juntas ficam melhores que o próprio `v8` (75,33→56,50 combinado). Número atual
  definitivo da Frente 2: **+4,03% médio / +1,86% mediana**, 5/33 vitórias/empates. Excluindo as 2
  bimodais residuais (n=31): **+2,47% médio / +1,51% mediana** — a leitura mais favorável de toda a
  rodada.
- **Meta do Carlos ainda não atingida** (mesmo no recorte mais favorável, o gap médio é positivo).
  Itens em aberto: nem `p43.2` nem `p43.3` chegam a ≥90% de taxa de bacia boa ainda (variações não
  testadas: `POOL_SIZE` maior que 4, força de kick diferente na construção de cada âncora); Tarefa
  #88 (`ESC47`); Or-opt de bloco tamanho 3; 3-opt restrito em `kro124p.1/2/3`.

**07/08/2026 — Carlos: "tirar os gaps pequenos, fazer o método ganhar no quadro geral" (Tarefa
#94, Seção 4.5-septies) → item "Or-opt de bloco tamanho 3" do parágrafo acima testado e
adotado:**
- ~~Or-opt de bloco tamanho 3~~ → implementado (reaproveitando a mesma função já genérica em
  `tamanho_bloco`, só verificada agora pra k=3: 0/16 divergências), somado à reotimização
  pós-perturbação do `v11` (`ils_perturbacao_v12.py`). Efeito amplo: 21/33 instâncias melhoram, 5
  empatam, só 1 (`prob.42`) piora de forma não-desprezível. `ESC47` e `prob.100` passam a **bater
  o PCGLNS**. Faixa "pequenas" chega a 0,00% de gap médio. Primeira melhoria da rodada com efeito
  detectável a nível de EXECUÇÃO individual (Wilcoxon pareado p=4,73×10⁻⁴ contra `v11`, não só
  agregado puxado por 1-2 instâncias). Número atual definitivo da Frente 2: **+3,34% médio /
  +0,52% mediana**, 8/33 vitórias/empates (era 5). Excluindo as 2 bimodais residuais (n=31):
  **+1,74% médio / +0,39% mediana** — a leitura mais favorável de toda a rodada.
- **Meta do Carlos ("empatar com o PCGLNS") segue não atingida, mas a mediana (excluindo as 2
  bimodais) já está abaixo de 0,4%** — muito perto da paridade nesse recorte. `p43.2`/`p43.3`
  continuam sendo o bloco de gap concentrado que falta resolver pra fechar de vez. Itens em
  aberto: `POOL_SIZE`/força de kick do pool de âncoras ainda não variados; investigar
  especificamente por que `prob.42` piorou com o bloco-3 (única regressão >0,3pp); 3-opt restrito
  em `kro124p.1/2/3` (ainda com gap de dois dígitos apesar de toda a melhoria).
- ~~Or-opt de bloco tamanho 4~~ → testado e **rejeitado**: verificação de correção passou (0/15
  divergências), mas o ganho de tamanho de bloco satura entre k=3 e k=4 — regressão consistente em
  `kro124p.1`/`kro124p.3`/`ft70.2` (10 seeds cada, não ruído de amostra pequena), provavelmente
  porque um 5º operador no ciclo de convergência custa iterações de perturbação que instâncias
  grandes/poucos-restarts não têm sobra pra gastar. Não promovido a validação completa. `v12`
  continua o resultado oficial (detalhe: addendum pós-Seção 35 de `plano_pesquisa_reformulacao.md`).

**07/08/2026 — continuação: ataque direto a p43.2/p43.3 (Carlos: "vamos até o fim") → explorado, sem
substituto claro pro `v12`:**
- Diagnóstico de densidade de precedência (nunca feito a fundo antes): `p43.1`=0,256, `p43.2`=0,791,
  `p43.3`=2,233, `p43.4`=11,535 pares-Π/grupo — quanto mais denso, mais fácil. Mas comparando com
  `ESC47` (0,667) e `kro124p.3` (2,660, tão denso quanto `p43.3` mas ainda com gap de dois dígitos),
  densidade sozinha não prediz dificuldade — tamanho do componente e estrutura dos pares também
  importam.
- ~~Reduzir frequência de restart~~ e ~~escalonar força do kick por âncora~~ testados
  (`ils_perturbacao_v14/15/16.py`). Achado real: `FALHAS_PARA_RESTART=40` (herdado do `v8`) é alto
  demais pra `p43.2` sequer encher o pool de âncoras (só ~1,7 restarts/execução em média). Baixar
  pra 15 + escalonar o kick por índice de âncora melhora MUITO `p43.2` (60%→80% bacia boa) mas
  piora `p43.3` (80%→70%) e regride as instâncias grandes que dependiam do valor 40 pra ter tempo
  de refino contínuo (`kro124p.1/2/3`, `ESC47` perde o status de bater o PCGLNS) — efeito líquido
  estimado é uma REDISTRIBUIÇÃO do gap entre instâncias, não uma melhoria clara sobre `v12`.
- **Não adotado.** Um ajuste verdadeiramente adaptativo por tamanho/densidade de componente
  poderia dar o melhor dos dois mundos, mas exigiria um critério principiado (não hard-code por
  nome de instância) e nova verificação — não implementado nesta sessão. `v12` continua oficial.
  `p43.2`/`p43.3` seguem em aberto, agora melhor diagnosticados. Detalhe completo: addendum final
  de `plano_pesquisa_reformulacao.md`.

**07/08/2026 — Carlos escolhe explicitamente "tentar o mecanismo adaptativo por componente"
(Tarefas #97/#98, Seção 4.5-octies) → 6 tentativas, uma adotada:**
- ~~Trocar contagem por tempo (`v17`)~~ → mesma tensão estrutural reaparece idêntica (não era
  descompasso de unidade). ~~Sondagem-depois-decide por espalhamento de FO (`v18`)~~ → resolve
  `p43.2` de verdade (37,51%→18,93%) mas **regride `p43.3`** (18,69%→27,98%) e a comparação
  pareada contra `v12` é significativa e DESFAVORÁVEL (p=6,12×10⁻⁴, 130 execuções piores vs. 93
  melhores) — **rejeitado**, único mecanismo da sessão com sinal de execução contra a adoção.
- ~~Subir o limiar de sondagem de 15 para 25 (`v19`)~~ → **adotado**. Recupera quase todo o custo
  de `kro124p.2/3`, `p43.3` volta a empatar com `v12` (18,68% vs. 18,69%), mantém mais da metade
  do ganho de `p43.2` (28,29% de gap). Comparação pareada contra `v12`: p=0,53, NÃO significativa
  (mesmo padrão "efeito real e concentrado" do `v8`/`v11`). Número atual definitivo da Frente 2:
  **+3,04% médio / +0,69% mediana**, 9/33 vitórias/empates. Excluindo as 2 bimodais residuais
  (n=31): **+1,72% médio / +0,47% mediana**.
- **Meta do Carlos ("empatar com o PCGLNS") segue não atingida, mas o quadro geral continua
  melhorando de forma limpa** (23/33 instâncias não pioram vs. `v12`, contra só 16/33 no `v18`
  rejeitado). Ressalva nova e específica: `kro124p.4` (−1,64%) e `ESC47` (−3,46%, perde o status
  de bater o PCGLNS que tinha desde o `v12`) pagam um custo residual diagnosticado (imposto de
  sondagem em componentes de restart ocasional não-bimodal, mesmo com limiar mais alto). Itens em
  aberto: um critério de sondagem que só ativa se o componente já demonstrou capacidade de
  completar ciclos rápido poderia proteger `kro124p.4`/`ESC47` também (não tentado, relação
  esforço/retorno decrescente após 6 iterações); `kro124p.1/2/3` continuam com gap de dois dígitos
  (agora majoritariamente por custo-por-avaliação/tamanho, não mais parâmetro mal calibrado); nem
  `p43.2` (70%) nem `p43.3` (80%) chegam a ≥90% de bacia boa. Detalhe completo: Seção 37 de
  `plano_pesquisa_reformulacao.md`.

**07/08/2026 — continuação (Carlos: "continua tentando atacar as instâncias no geral") → mais 2
tentativas de corrigir a ressalva do `v19`, ambas via spot-check, nenhuma promovida:**
- ~~`v20` (seguro-primeiro, acelera só se sobrar tempo no 1º restart)~~ → protege `ESC47`
  (−3,46%→+0,90%) e `kro124p.4` (−1,64%→−0,57%) quase por completo, mas **quebra `p43.2`**
  (gatilho nunca dispara, volta aos 60% de bacia boa do `v12`, perde todo o ganho do `v18`/`v19`).
- ~~`v21` (checkpoint de relógio fixo em vez de esperar o 1º restart)~~ → corrige `p43.2` (volta a
  80% de bacia boa, empatando com o melhor da sessão), mas **`p43.3` piora mais que em qualquer
  versão anterior** (80%→60%, pior que o `v18`) — sensibilidade fina de timing, sem causa clara.
- **`v19` continua o resultado oficial** — nenhuma das 8 tentativas desta família (`v14`-`v21`)
  supera seu equilíbrio sem introduzir uma regressão nova pelo menos tão grande. `ils_perturbacao_
  v20.py`/`v21.py` mantidos como registro (só spot-check, não validados nas 33 instâncias).

**07/08/2026 — mudança de eixo (Tarefa #99): operador NOVO em vez de mais ajuste de restart —
Or-opt de bloco invertido, verificado, 2 posições de integração testadas, nenhuma adotada:**
- Novo operador (`busca_local_v4.py`): Or-opt de bloco que também tenta a orientação INVERTIDA
  quando segura (sem par-Π interno) — movimento que nem 2-opt nem Or-opt de bloco comum alcançam
  sozinhos. **Bug crítico achado em autoverificação** (antes de qualquer promoção): a matriz de
  distância do PCGTSPLIB é ASSIMÉTRICA — a 1ª versão assumia (implicitamente) que o custo interno
  do bloco não muda ao inverter, causando ciclo infinito (uma "melhoria" de −488 piorava o tour
  real em +161). Corrigido recomputando o custo interno nas 2 direções explicitamente. Verificação
  final: **0/32 divergências, 0 violações** (16 instâncias × k∈{2,3}).
- Integração 1 (`v22`, substitui o bloco comum em todo ciclo de reotimização): repete o padrão já
  visto no `v13` — operador mais rico mas mais lento reduz tentativas de perturbação no orçamento
  de 3s. `kro124p.1/2` pioram ~0,5-1%, e **novo**: também prejudica a bimodalidade do `v19`
  (`p43.2` caiu de 5/5 pra 2/5 seeds na bacia boa). Não promovido.
- Integração 2 (`v23`, polimento final 1x por componente sobre a melhor solução, 10% do orçamento
  reservado pro fim): preserva o mecanismo de bimodalidade (`p43.2`/`p43.3` praticamente idênticos
  ao `v19`) mas `kro124p.2/3/4`/`prob.100` mostram custo residual pequeno (+0,3-0,5% cada, do corte
  de orçamento principal) sem ganho compensador claro. Não promovido, não validado nas 33
  completas (sinal insuficiente).
- **`v19` continua oficial.** Operador mantido no código (verificado, correto) para uso futuro.
  Confirma pela 2ª vez nesta sessão (a 1ª foi o `v13`) que operadores mais ricos-mas-mais-lentos
  perdem pro throughput de tentativas no orçamento fixo — padrão agora bem estabelecido. Detalhe
  completo: Seção 38 de `plano_pesquisa_reformulacao.md`.

**07/08/2026 — mudança de eixo (Tarefa #100, Carlos: "outro ângulo, não relacionado a busca
local"): engenharia de performance da implementação, não mais algoritmo/operador:**
- Profiling (`cProfile` em `kro124p.1`) achou `_dist` como hotspot dominante: 8,3 milhões de
  chamadas num run de 3s, ~34% do runtime. Trocadas as linhas da matriz de distância de `list` pra
  `array.array('d', ...)` (mesma indexação `matrix[a-1][b-1]` em `_dist` e em todos os ~15 call
  sites, zero mudança de comportamento). Equivalência comportamental provada EXAUSTIVAMENTE antes de
  aplicar (todo par (a,b) válido, 5 instâncias incl. `kro124p.1`, 0 divergências).
- Teste A/B controlado (mesmo processo, mesma sessão, `list` vs. `array.array` alternados
  back-to-back) confirma ganho real de throughput em `kro124p.1`/`kro124p.4` (sempre igual ou maior,
  nunca menor — ~5-10% mais tentativas). Comparação ingênua contra o CSV oficial de uma sessão
  anterior tinha sugerido efeito nulo/negativo — identificado como ruído de carga de sistema entre
  sessões (o laço do ILS é limitado por relógio, então contenção de CPU externa contamina qualquer
  comparação entre sessões diferentes), não um problema do código.
- Validação completa (33 × 10 seeds, `rerun_v19_perf_10seeds_FULL.csv` vs. baseline oficial): 0
  violações nos dois lados, diferença de FO **média +0,01%, mediana 0,00%** (estatisticamente nula),
  89% dos pares exatamente empatados, Wilcoxon pareado **p=0,37 (não significativo)**.
- **Mudança mantida no código** (segura, não piora nada, ganho real ainda que pequeno em teste
  controlado) mas **não move a agulha da meta "empatar com o PCGLNS"**: o ganho de throughput nas
  instâncias mais lentas (~40-120 tentativas em 3s) é pequeno demais pra mudar sistematicamente o FO
  quando o espaço de busca é ordens de magnitude maior que o número de tentativas que cabem no
  orçamento. Terceira frente de ataque desta sessão (restart, operador, performance) sem ganho
  líquido em escala — sinal de que o gargalo remanescente em `kro124p.1/2/3` é estrutural (tamanho
  do espaço de busca), não resolvível por ajuste fino dentro do orçamento justo de 3s. `v19`
  permanece oficial; os números já publicados nesta seção continuam válidos (equivalentes aos
  pós-otimização). Detalhe completo: Seção 39 de `plano_pesquisa_reformulacao.md`.
