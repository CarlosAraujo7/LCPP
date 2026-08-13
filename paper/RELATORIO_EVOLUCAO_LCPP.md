# Relatório de Evolução do Projeto — *Laser Cutting Path Planning* (LCPP) para o EJOR

**Data:** 09/08/2026 · **Escopo:** comparativo entre a versão antiga do trabalho (heurística
isolada) e o estado atual (LCPP ancorado como vertente do PCGTSP/HCPP).

Este relatório sintetiza o que o trabalho era, por que foi reposicionado, como o LCPP funciona
hoje, quais instâncias e métodos temos, e quais resultados e melhorias separam as duas fases.
Os gráficos foram gerados a partir dos dados reais do repositório (não são ilustrações).

---

## 1. Resumo executivo

| | **Antes** | **Agora** |
|---|---|---|
| Enquadramento | Heurística própria para problema **formulado pela equipe** ("isolado") | LCPP formalmente posicionado na **interseção PCGTSP ∩ HCPP**, com o RPP como caso comum; ancorado em linhagem publicada (inclusive no próprio EJOR) |
| Baselines | Estado da arte **evolutivo da aplicação** (GA/BRKGA; Amaro/Junior et al. 2023) | **PCGLNS** (ALNS de referência do PCGTSP) + **CP-SAT/PCGTSP-BnB** (ótimo) + **VNS sobre GTSP** (2ª heurística independente) |
| Instâncias | 50 layouts industriais (lit.) + 282 sintéticas próprias | As mesmas **+ 33 PCGTSPLIB reais** + bibliotecas externas catalogadas (GTSP-LIB, GTSP+-LIB, ESICUP) |
| Resultado central | Ganhos de até **14%** vs baseline evolutivo, 50 instâncias | **282/282 vitórias** vs PCGLNS (média **−0,72%**), mais ótimos comprovados vs CP-SAT/BnB na Frente 2 |
| Rigor | Ablação mostrava que nenhum refino pós-construtivo ajudava | **Busca local revisada** (vizinhos amplos) que fecha o gap; **2 bugs de precedência corrigidos**; **significância estatística** |

A mudança central foi de **moldura**: sair de "inventamos uma heurística para um problema novo"
para "**o LCPP é uma especialização geométrica do PCGTSP**; nossa heurística geométrica compete —
e vence — contra a referência do problema mais geral, e ainda roda em nossa direção oposta nos
benchmarks abstratos publicados".

---

## 2. ANTES — a heurística isolada (versão antiga do artigo)

### 2.1 O problema
O *Laser Cutting Path Planning Problem* (LCPP): dado um layout 2D de aninhamento (peças
poligonais, possivelmente com furos), determinar um caminho executável que corte todos os
contornos minimizando o **tempo total de operação**, sujeito a precedência ("furos antes do
contorno externo") e restrições tecnológicas. O custo é decomposto em
`T_total = Σ (tempo de corte) + Σ (tempo de deslocamento em vazio / air moves) + perfuração`,
com deslocamentos medidos em **distância de Chebyshev** (movimento simultâneo dos eixos).

### 2.2 A heurística híbrida
A estratégia proposta (mantida até hoje, com refinamentos) é um pipeline modular e leve
(`heuristic/`):

1. **QuadTree** — decomposição espacial do layout; explicita localidade e reduz interações O(n²);
2. **KD-Tree / vizinho-mais-próximo** — grafo esparso de proximidade entre vértices;
3. **MST** — árvore geradora mínima conectando os vértices (minimiza deslocamentos longos);
4. **DFS ciente de precedência** — gera a sequência de corte respeitando buraco-antes-do-externo;
5. **Refino local pós-construtivo** — pequenos operadores sobre decisões estruturais (D1–D4).

Tempos **sub-segundo** (mediana <50 ms na versão antiga) — viabilizando replanejamento reativo.

### 2.3 Métodos de referência (evolutivos)
Como o LCPP era tratado como problema isolado, a comparação era feita contra o estado da arte
**evolutivo da aplicação** — o baseline de Amaro/Junior et al. (2023) — reimplementado com:

- **GA** — Algoritmo Genético (DEAP): população 5000, crossover 0,75, mutação 0,15, parada 100;
  indivíduo = ordem de arestas + direção de corte; fitness = custo Chebyshev.
- **BRKGA** — Algoritmo Genético de Chaves Aleatórias Viciadas (DEAP): população 5000, elite 0,3,
  mutação 0,1; mesma decodificação.

*(`reference_methods/genetic_algorithm.py`, `reference_methods/brkga.py`)*

### 2.4 Instâncias
- **50 de literatura** (`instances/original/`): 25 layouts × {packing, separated}, oriundos da
  coleção clássica de *nesting* do **ESICUP** (albano, blaz1-3, dighe1-2, fu, instance_01_*,
  inst_art_01_26pol_hole, rco1-3, shapes2/4, spfc_instance, trousers) — o mesmo conjunto usado por
  Amaro2023.
- **282 sintéticas próprias** (`instances/generated/`), em duas famílias:
  - **150 composicionais** (`art_1`–`art_25` × {regular, irregular, hole} × {pack, sep});
  - **132 inspiradas na literatura** (33 layouts clássicos × {base, `_mod`} × {pack, sep}).

### 2.5 Estudo de ablação (332 instâncias, 7 variantes)
Sobre o pool de 332 instâncias (50 lit. + 282 sintéticas), testou-se o efeito de 6 refinamentos
pós-construtivos — **enumeração de raiz**, **permutação de filhos**, **2-opt sobre ordem dos
filhos**, **enumeração de vértice inicial**, **edge-swap sobre a MST** e a combinação
`all_variants` — contra a construção `original`. Medindo o delta percentual relativo à construção,
por instância, excluindo timeouts (`ablation_study/results/all_results.csv`):

| Variante | Delta médio % | Delta mediano % |
|---|---|---|
| original | 0,000 | 0,000 |
| child_2opt / child_perm / root_enum | ~0,000 | 0,000 |
| vertex_enum | +0,006 | +0,000 |
| edge_swap / all_variants | ≈0 (−0,01) | 0,000 |

**Conclusão da época:** nenhum refinamento pós-construtivo produzia ganho mensurável — a
construção já era, para fins práticos, um ótimo local relativo àquelas vizinhanças. É exatamente
isso que a Figura 4 mostra (todos os pontos na linha do zero): `fig4_ablacao_delta_relativo.png`.

### 2.6 Resultados antigos e limitações
- Highlights da versão antiga: ganhos de **até 14%** vs estado da arte evolutivo (Amaro2023) em
  50 layouts industriais, com tempo sub-segundo. *(Houve inconsistência entre versões: a submissão
  antiga citava "até 27%"; a versão auditada/paper_final cita 14%.)*
- **Limitação estrutural identificada pelo orientador:** o problema era **formulação própria** e
  as instâncias eram **criadas pela equipe** → o trabalho parecia "isolado" na literatura → pouco
  atrativo para um periódico de primeiro escalão como o EJOR.

## 3. A LACUNA — por que reformular

O diagnóstico (registrado em `docs/Contexto.txt` e `paper/escopo_submissao_ejor.md`): método bom,
mas sem **ancoragem** em estados da arte de problemas correlatos nem uso de instâncias já
consagradas nesses problemas. A resposta foi procurar formulações similares ao corte a laser,
identificando o **PCGTSP** como a ponte natural.

---

## 4. AGORA — o LCPP ancorado em PCGTSP/HCPP

### 4.1 Como o LCPP funciona (formulação atual)
Formalização em `paper/latex/sections/definicao_problema.tex` com premissas explícitas (A1–A6):

- **Contornos** `C = {B_p} ∪ {H_p,h}` (externos + furos);
- **Precedência** `Π ⊆ C×C`: `(u,v) ∈ Π` ⟺ `u` está estritamente contido em `v` (furo antes do
  externo) → DAG;
- **Cinemática:** corte a velocidade constante; **air moves** na métrica de **Chebyshev**
  (ponderada se as velocidades dos eixos diferem);
- Cada contorno tem um **conjunto finito de pontos de perfuração candidatos** `S_i` (decisões
  contínuas discretizadas).

Com isso, o LCPP se reduz a:
- **sem discretização / 1 candidato** → **ATSP com precedência** (LCPP-Dec ∈ NP, NP-difícil via
  redução do RTSP retilíneo);
- **com seleção discretizada de pontos** → **GTSP com precedência** = **PCGTSP**.

### 4.2 O enquadramento na interseção de problemas
A contribuição teórica nova (Proposição formal, prova em 3 partes): **o LCPP vive na interseção
de duas famílias**, com o RPP como caso comum quando Π = ∅:

| Mundo | Objeto visitado | Problema base | Com grupos | Com precedência |
|---|---|---|---|---|
| *Node routing* | Vértices | TSP | GTSP | **PCGTSP = LCPP** |
| *Arc routing* | Arestas/arcos | CPP | RPP | **HCPP** |

- Sob **node routing**, contornos → nós (pontos de perfuração) com precedência = PCGTSP.
- Sob **arc routing**, contornos → arestas obrigatórias com precedência (holes ≺ externo) = HCPP;
  sem hierarquia, = RPP (corte como RPP já aparece em Silva et al. 2019 e Rodrigues & Soeiro 2012).
- As duas reduções partem do mesmo grafo subjacente e coincidem na mesma instância de RPP quando
  Π = ∅ — fechando o "triângulo" LCPP ↔ HCPP ↔ PCGTSP que, até onde sabemos, **nenhum trabalho
  anterior estabeleceu explicitamente**.

**Conexão com a literatura (mesma linhagem publicada no EJOR):** o grupo de Khachay/Petunin et al.
== **PCGTSP** (Salman, Ekstedt & Damaschke 2020 — PCGTSPLIB), **branch-and-cut no EJOR** (Khachay
et al. 2023), o **PCGLNS** (única metaheurística genérica publicada) e o **GSCCP** — o problema de
corte de layouts 2D via CNC, na prática o mesmo que o LCPP, mas resolvido por métodos exatos/DP
que escalam a dezenas de grupos. **Observação de generalidade:** Chebyshev (L∞) e Manhattan (L1)
são isométricas sob rotação de 45° — o LCPP cobre máquinas com interpolação simultânea e, sob
transformação, máquinas de movimento sequencial.

### 4.3 Instâncias (estado atual)
| Conjunto | Qtd | Proveniência / Papel |
|---|---|---|
| (I) 282 sintéticas próprias | 282 | 150 composicionais + 132 inspiradas na literatura; auditadas por assinatura de forma contra o ESICUP |
| (II) 33 PCGTSPLIB reais | 33 | Benchmarks clássicos (ESC*, br17, ft53/70, kro124p, p43, prob, rbg, ry48p…) — abstratos, sem geometria |
| (III) 50 de literatura (ESICUP) | 46 válidas | mesmas do baseline antigo de Amaro2023 |
| Bibliotecas externas catalogadas | ~1078 | GTSP-LIB (88), GTSP+-LIB, ESICUP (14 datasets), Zhang2024 (6 .pack) — base p/ trabalho futuro |

### 4.4 Métodos de comparação (baselines)
- **PCGLNS** — principal, ALNS em Julia, estado da arte publicada para PCGTSP (substitui o baseline
  evolutivo específico da aplicação). Instâncias geométricas são **convertidas** para PCGTSP;
- **CP-SAT próprio + bounds do PCGTSP-BnB** — segundo baseline de **otimalidade** (6 instâncias
  pequenas com ótimo (quase-)provado);
- **VNS sobre modelo GTSP** (inspirado em Zhang et al. 2024) — segunda heurística **independente**,
  aplicada ao conjunto (II);
- **Busca local revisada** da própria heurística (MST verdadeira + edge-swap + ILS com Or-opt,
  2-opt, double-bridge e mecanismo adaptativo de detecção de bimodalidade).

### 4.5 Resultados atuais

#### Frente 1 — 282 instâncias próprias vs PCGLNS (resultado central)
A heurística (com busca local forte), convertida para PCGTSP, **vence as 282/282 instâncias**.
Dados de `comparacao_282_FORTALECIDA.csv` (execução integral e fresca, verificação independente):

| Categoria | n | Δ médio | Δ mín | Δ máx | Vitórias |
|---|---|---|---|---|---|
| regular | 50 | −0,91% | −1,72% | −0,58% | 50/50 |
| irregular | 50 | −0,70% | −0,91% | −0,49% | 50/50 |
| hole (precedência) | 50 | −0,31% | −0,70% | −0,02% | 50/50 |
| inspiradas na literatura | 132 | −0,82% | −1,31% | −0,35% | 132/132 |
| **Total** | **282** | **−0,72%** | −1,72% | −0,02% | **282/282** |

Sem a busca local, eram 269/282 (95,4%) com −0,66% — a busca local revisada fechou as derrotas
restantes. A magnitude é modesta por razão **estrutural comprovada**: o deslocamento em vazio
(único componente que a busca local pode reduzir) é em média **0,467% do FO** (mediana 0,36%) — o
corte de perímetro domina e é constante por construção.

**Significância estatística:** Wilcoxon signed-rank, **p = 5,4×10⁻⁴⁸**, effect size **r = −1,00**
(máximo não-paramétrico possível, consequência das 282/282 vitórias), IC bootstrap 95% [−0,75%,
−0,69%] exclui zero em todas as categorias.

#### Frente 3 — 50 instâncias de literatura/ESICUP vs PCGLNS (46 válidas)
Comparação externa, honesta e mais equilibrada: **sem vantagem estatisticamente distinguível de
zero** (Δ total +0,70%, 23/46 vitórias) — uma verificação de que a vantagem do conjunto sintético
não é inteiramente artefato de proveniência. A busca local aqui não ajuda no agregado (Wilcoxon
pareado p=0,322): cerca de metade das execuções termina idêntica à construção; teto de
deslocamento em vazio maior (média 1,32%) mas orçamento insuficiente para explorá-lo.

#### Frente 2 — 33 PCGTSPLIB reais vs PCGLNS (heurística direta, sem adaptação geométrica)
A heurística roda **diretamente** nos benchmarks abstratos. Resultado oficial (**v19**, 10 seeds,
orçamento 3 s, `frente2_estratificada_v19_10seeds.csv`):

| Métrica | v5 (06/08) | v6 | v8 | v10 | v11 | v12 | **v19 (atual)** |
|---|---|---|---|---|---|---|---|
| Gap médio vs PCGLNS | +12,54% | +7,90% | +6,59% | +4,95% | +4,03% | +3,34% | **+3,04%** |
| Gap mediano | +4,65% | +3,45% | +3,61% | +1,51% | +1,86% | +0,52% | **+0,69%** |
| Vitórias/empates | 0 | 1 | 3 | 6 | 5 | 8 | **9** |

- Excluindo as bimodais `p43.2`/`p43.3` (n=31): gap médio **+1,72%**, mediana **+0,47%**.
- **vs VNS (2ª heurística independente): vence em 30/33 instâncias.**
- **Ótimos comprovados (CP-SAT/BnB):** em `ESC07`, `ESC12`, `ESC25`, `ESC63` a heurística acerta o
  ótimo em **todas** as 10 sementes; em `br17.12`/`p43.4` fica ≤0,5% na média e acerta no melhor
  caso. Notável: em `ESC25` o PCGLNS fica a 5,28% do ótimo enquanto a heurística acerta exato.
- **Robustez da precedência:** 0 violações de Π em 282+33 instâncias (até 5.329 pares), verificadas
  de forma independente.
- **Casos-limite:** `p43.2`/`p43.3` são bimodais (CV ~33%/31%), tratadas pelo mecanismo adaptativo
  de restart; `kro124p.1-4` (até 534 cidades) mostram gap residual por escala do espaço de busca
  (~40 perturbações/3 s) vs orçamento fixo — não por deficiência do mecanismo.

**Nota de processo (transparência):** durante a Frente 2 foram encontrados e corrigidos **dois
bugs reais de precedência cíclica** (detecção via solver exato CP-SAT e via verificação viva), o
que levou à re-execução completa da Frente 2 — os números finais acima já incorporam essas
correções.

## 5. Comparativo Antes × Depois

| Critério | Antes | Depois | Ganho |
|---|---|---|---|
| Ancoragem teórica | Problema formulado pela equipe, isolado | Proposição formal na interseção PCGTSP∩HCPP, RPP = caso Π=∅; diferenciado de Khachay (EJOR 2023) e GSCCP | Contribuição teórica nova |
| Baseline principal | Evolutivo específico (GA/BRKGA vs Amaro2023) | **PCGLNS** (referência publicada do problema geral) + CP-SAT/BnB (ótimo) + VNS (2ª heurística) | 3 baselines independentes |
| Instâncias | 50 (lit.) + 282 (próprias) | + 33 PCGTSPLIB reais + bibliotecas externas catalogadas | Benchmark público de 3ºs |
| Resultado principal | Ganho até 14% em 50 instâncias | **282/282 vitórias** vs PCGLNS (−0,72%) + ótimos provados vs CP-SAT/BnB | Mais abrangente e com ótimos de referência |
| Busca local | Vizinhanças restritas (1 decisão por vez) — nenhuma ajudava | Vizinhanças amplas (Or-opt, 2-opt, double-bridge, ILS, restart adaptativo) | Fecha categoria de derrotas na Frente 1; gap da Frente 2 +12,5%→+3,0% |
| Rigor/verificação | FO reportada | Protocolo de verificação independente (recompute, estrutural, Π, invocação direta Julia); significância com p + effect size + bootstrap CI | 2 bugs reais encontrados/corrigidos |
| Escalabilidade | Sub-segundo (mediana <50 ms) | Construção sub-segundo; busca local sob orçamento até 3 s; escala a milhares de contornos | Mantido |

## 6. Melhorias e contribuições (o que o estado atual entrega)

1. **Contribuição teórica original:** posicionamento do LCPP na interseção PCGTSP–HCPP com o RPP
   como caso comum (prova em 3 partes, em `definicao_problema.tex`).
2. **Baselines legitimados:** PCGLNS (referência do problema mais geral) + ótimos via CP-SAT/BnB +
   VNS independente — deixa de depender de um único método evolutivo específico da aplicação.
3. **Instâncias de terceiros:** usa o PCGTSPLIB (benchmark público) e bibliotecas externas
   (GTSP-LIB, GTSP+-LIB, ESICUP), em vez de só instâncias próprias.
4. **Busca local revisada** com vizinhanças amplas, precedência-consciente e detecção de
   bimodalidade em tempo real.
5. **Rigor metodológico:** verificação independente de todo resultado, significância estatística
   com effect size e intervalos de confiança, e a correção honesta de 2 bugs de precedência —
   pontos fortes para a revisão por pares.

## 7. Gráficos (gerados a partir dos dados reais em `paper/relatorio_figs/`)

| Arquivo | Conteúdo |
|---|---|
| `fig1_frente1_delta_por_categoria.png` | Delta % vs PCGLNS, 282 instâncias, por categoria (boxplot) |
| `fig2_frente2_gap_por_instancia.png` | Gap % vs PCGLNS, 33 instâncias PCGTSPLIB (v19), por instância e tier |
| `fig3_frente2_progressao_versoes.png` | Evolução do gap médio/mediano v5→v19 (12 versões) |
| `fig4_ablacao_delta_relativo.png` | Ablação — delta % dos refinamentos vs construção (≈ zero) |

Script reproduzível: `gerar_graficos_relatorio.py`.

![Frente 1 — delta por categoria](relatorio_figs/fig1_frente1_delta_por_categoria.png)

![Frente 2 — gap por instância (v19)](relatorio_figs/fig2_frente2_gap_por_instancia.png)

![Frente 2 — progressão das versões](relatorio_figs/fig3_frente2_progressao_versoes.png)

![Ablação — delta dos refinamentos](relatorio_figs/fig4_ablacao_delta_relativo.png)

## 8. Status de escrita e pendências (para chegar a um rascunho submissível)

Conforme `paper/escopo_submissao_ejor.md`, o **conteúdo científico já está pronto**; falta
**escrever**:
- `sections/resultados.tex`: fechar §7.3–7.6 (execução direta nas 33 PCGTSPLIB, decisão sobre a
  comparação legada com Junior et al. 2023, tempo/escalabilidade, casos-limite);
- `sections/conclusao.tex` (0% — e o roteiro atual menciona "prova pendente", já desatualizado);
- Mecânica Elsevier: converter para `elsarticle`, Highlights, graphical abstract, CRediT, Data
  Availability Statement (fase de submissão).

**Observação de consistência a revisar:** a tabela do `resultados.tex` ainda mostra Δ total −0,65%
na Frente 1, enquanto o valor auditado no repositório (`comparacao_282_FORTALECIDA.csv` e o
consolidado) é **−0,72%**. Vale alinhar o `.tex` ao valor dos dados antes da submissão.

## 9. Fontes dos números (localização no repositório)

- Dados Frente 1: `pcgtsp_comparison/comparacao_282_FORTALECIDA.csv`, `busca_local_frente1_282.csv`,
  `teto_teorico_282.csv`.
- Dados Frente 2: `pcgtsp_comparison/frente2_estratificada_v19_10seeds.csv`,
  `rerun_v19_10seeds_FULL.csv`, `variancia_10seeds_33_instancias_v19_RESUMO.csv`.
- Significância: `pcgtsp_comparison/significancia_estatistica.csv` (+ `.py`).
- Ótimos CP-SAT/BnB: `pcgtsp_comparison/pcgtsp_exact_cpsat.py`, `segundo_baseline_*`.
- Ablação: `ablation_study/results/all_results.csv`, `ablation_study/analysis/analyze.py`.
- Heurística: `heuristic/` (geometry, graph_routing, quadtree, main) e `ablation_study/src/`.
- Referências evolutivas: `reference_methods/` (GA, BRKGA).
- Texto do artigo atual: `paper/latex/` (introducao, revisao_literatura, definicao_problema,
  heuristica, busca_local, config_experimental, resultados, conclusao).
- Documentos de contexto: `docs/Contexto.txt`, `docs/LEIA-ME.md`,
  `paper/contexto_artigo_anterior.md`, `paper/plano_pesquisa_reformulacao.md`,
  `paper/resultados_consolidados_heuristica.md`, `paper/escopo_submissao_ejor.md`,
  `instances/CATALOGO.md`.




