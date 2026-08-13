# Contexto do artigo anterior (versão pré-reorganização)

> **Por que este arquivo existe:** as três pastas LaTeX do artigo (`submission_ejor/`,
> `template_ejor_padrao/` e `laser cutting/latex_template_ejor/`) foram excluídas na
> reorganização de 2026-07-29, a pedido do Carlos ("pode excluir todas essas pastas
> latex depois de ler... e montar um contexto"). Este documento preserva o conteúdo
> científico da versão mais completa encontrada (`latex_template_ejor/paper_final/`,
> que continha `template_ejor.tex` + o capítulo técnico companion
> `refinements_dissertation.tex`) para servir de base à reescrita do artigo à luz das
> ideias do `Contexto.txt` (ligação com HCPP, RPP e PCGTSP na literatura).
>
> **Aviso de inconsistência entre versões:** a versão em `submission_ejor/`
> (1614 linhas, twocolumn) tinha nos highlights "gains reach up to 27% over a
> baseline", enquanto esta versão (`paper_final`, 902 linhas, single column) diz
> "gains of up to 14%". Os números de 14% (tabelas cheias, ver abaixo) parecem ser
> os mais recentes/auditados — mas vale conferir os dois antes de reusar qualquer
> número na reescrita.

## Metadados

- **Título:** *A Hybrid Strategy for Laser Cutting Path Optimization*
- **Revista-alvo:** European Journal of Operational Research (EJOR)
- **Autores:** Bonfim Amaro Junior (UECE, correspondente) · Marcio Costa Santos (UFMG) ·
  Guilherme Nepomuceno de Carvalho (UECE) · Plácido Rogério Pinheiro (UNIFOR)
- **Documento companion (não submetido ao periódico):** *Post-Construction
  Local-Search Refinements for the LCPP: Design, Complexity, and an Extended
  Empirical Ablation* — capítulo técnico estendido (nível de dissertação) que
  detalha a ablação de 332 instâncias resumida em uma subseção do artigo.

## Highlights (versão paper_final)

- LCPP is formalized as a precedence-constrained generalized routing problem.
- A hybrid QuadTree-KNN-MST pipeline solves large-scale cutting layouts.
- Tested on 50 industrial layouts, gains of up to 14% over the state-of-the-art of Amaro2023.
- 332-instance refinement ablation (50 lit. + 282 synthetic) confirms near-optimality.
- The router runs sub-second, enabling reactive, in-process replanning.

## Abstract

This paper addresses the *Laser Cutting Path Planning Problem* (LCPP): given a valid 2D
nesting layout composed of polygonal parts (possibly with holes), the goal is to determine
an executable path that cuts every contour while minimizing the makespan, subject to
precedence and technological constraints. The LCPP is formalized as a precedence-constrained
generalized routing problem in which (i) each contour must be cut exactly once; (ii) internal
contours (holes) must precede their corresponding external contours; (iii) the cutting path is
a single route that alternates non-cutting travel (*air moves*) with cutting segments; and
(iv) the total time accounts for travel, piercing, and cutting at a constant feed rate. This
yields an NP-hard problem closely related to the precedence-constrained ATSP/GTSP.

A lightweight hybrid strategy is presented that couples spatial decomposition with
contact-aware routing: a QuadTree-based partition that exposes locality; a sparse inter-part
graph that encodes precedence and island relations; and a hierarchical path-generation
procedure with fast improvement moves. On 50 public, industrial-style layouts (connected and
separated nests), the proposed method improves on the best known results of Amaro2023 by up
to 14% (on `trousers` and `inst_art_01_26pol_hole`), with a median runtime below 50 ms — several
orders of magnitude faster than the evolutionary baselines — while preserving feasibility in
every case. The constructive heuristic is further stress-tested with five post-construction
local-search and exhaustive-enumeration refinements over an extended pool of 332 instances (the
original 50 literature layouts plus 282 purpose-built synthetic instances spanning a wider range
of sizes and geometric regimes); none of the tested operators yields further meaningful gains,
indicating that the construction phase already extracts most of the attainable solution quality.
The formulation and the two complementary evaluations (external comparison on 50 instances;
internal refinement ablation on 332) reported here provide a solid basis for reproducible
research on cutting-path optimization.

**Keywords:** Routing · Laser Cutting Path Planning · Trajectory Optimization ·
Precedence-Constrained GTSP · CNC Manufacturing

## Contribuições (como listadas no artigo)

1. **Formal model.** Rigorous mathematical formulation of the LCPP as a generalized routing
   problem with precedence, with clear assumptions, variables, and constraints.
2. **Hybrid heuristic.** Modular, lightweight strategy combining spatial decomposition,
   precedence-aware graph construction, and hierarchical path generation with local moves.
3. **Empirical study.** Evaluation on 50 layouts (connected/separated) against the
   evolutionary state-of-the-art of Amaro2023 — consistent gains or near-ties, sub-second runtimes.
4. **Extended refinement ablation.** Post-construction study of five refinement operators over
   332 instances, showing the constructive heuristic is already, for practical purposes, a local
   optimum with respect to every neighborhood considered.

## Revisão de literatura — as 5 vertentes usadas no artigo

O artigo organiza os trabalhos relacionados em 5 vertentes complementares (útil para
comparar com o novo mapeamento HCPP/RPP/PCGTSP do `Contexto.txt`):

1. **Formulações por granularidade geométrica** (Dewil2016): de visitar regiões poligonais
   inteiras (GTSP; Xie2010, Yu2014) até visitar vizinhanças de pontos (TSP-N; ARKIN1994),
   passando por TSP clássico (Khan2000, Erdos2013) e *touring polygons* (Chvatal2010, AHADI2014).
2. **Modos de corte e restrições de entrada** (dewil2014construction): *continuous cutting*
   (ARKIN1994, Kumar1998), *vertex cutting* (MANBER, MOREIRA2007), *intermittent cutting*
   (Gerfinkel1999, Rodrigues2012). A estratégia proposta fica entre vertex-fixo e intermitente.
3. **Modelos de programação matemática** (dewil2011cutting, dewil2014construction): MIP com
   precedência "buracos antes do contorno externo".
4. **Abordagens exatas/grafo** (franklina, golden1981capacitated, USBERTI2011): ótimo só até
   ~560 nós / 712 arestas — muito aquém da escala industrial.
5. **Heurísticas/metaheurísticas**: heurística gravitacional (MOREIRA2007); GTSP híbrido com
   simulated annealing + ALNS (hajad2020); FACO — ant colony focada (Skinderowicz_2022); e o
   principal baseline comparado, **Amaro2023**, que integra velocidades de ar/corte num modelo
   LCPP baseado em grafo com ABRKGA (CHAVES2018) + heurísticas Eulerianas.

**Gap identificado:** modelos exatos tipo TSP são rigorosos mas não escalam; metaheurísticas
escalam mas dependem de engenharia específica do problema. Motiva a estratégia híbrida:
(i) explorar estrutura espacial, (ii) codificar precedência/ilhas explicitamente,
(iii) manter melhorias locais leves dentro de orçamentos de tempo apertados.

## Definição formal do problema (Seção 3 do artigo)

**Premissas (A1–A6):**
- A1 (Geometria): partes são polígonos simples (possivelmente não convexos) com interiores
  disjuntos; buracos são polígonos simples estritamente contidos nos respectivos polígonos externos.
- A2 (Cinemática): cabeça executa *air moves* (laser off) e *cutting moves* (laser on).
  Perfuração custa $\tau_p \ge 0$ fixo por corte contínuo. Corte a velocidade constante $v_c>0$.
- A3 (Continuidade): cada contorno é cortado uma vez, em um único movimento contínuo.
- A4 (Independência de eixos): eixos lineares comandados independentemente; tempo de air move
  dominado pelo eixo mais lento.
- A5 (Métrica de deslocamento): tempo de air move é proporcional à distância de **Chebyshev**
  ($L_\infty$), refletindo (A4); se velocidades máximas diferem, usa-se $L_\infty$ ponderada.
- A6 (Factibilidade): nesting é cut-feasible (sem overlap interno, buracos propriamente contidos).

**Entidades:** $\mathcal{P}$ = conjunto de peças; cada peça tem um polígono externo $B_p$ e
buracos $H_{p,h}$. Contornos a cortar: $\mathcal{C} = \{B_p\} \cup \{H_{p,h}\}$.
Precedência $\Pi \subseteq \mathcal{C}\times\mathcal{C}$: $(u,v)\in\Pi$ sse $u$ é buraco de $v$
("holes before the outer contour") — é uma ordem parcial (DAG).

**Tempo de corte:** $T_i^{cut} = L_i/v_c + \tau_p$ (independente da ordem global).

**Distância de Chebyshev ponderada:** $c(p,q) = \max\{|x_p-x_q|/v_x,\ |y_p-y_q|/v_y\}$.
Minimizar $T_{total}$ equivale a minimizar o tempo total de air-move medido nessa métrica
(já que o termo de corte é constante uma vez fixados os pontos de perfuração $s_i$).

**Discretização (visão GTSP):** cada contorno $\partial i$ é aproximado por candidatos
$S_i = \{s_{i1}, \dots\}$; escolher exatamente um candidato por contorno = um grupo por
contorno, i.e., um GTSP.

**Modelos de programação inteira:**
- **(F1) ATSP com precedência (MTZ):** variáveis $y_{ij}$ (sucessor imediato) + $u_i$ (ordem
  MTZ); restrições de um sucessor/predecessor, eliminação de subciclos MTZ, e precedência
  $u_u + 1 \le u_v\ \forall (u,v)\in\Pi$. Variantes de depósito para ciclo fechado / caminho
  aberto / destino fixo.
- **(F2) Fluxo de commodity única (OCF):** variáveis de fluxo $f_{ij}\ge 0$ eliminam subciclos
  de forma mais justa que MTZ — **este é o mecanismo efetivamente adotado no modelo proposto**
  (Seção 4, abaixo).

**Complexidade:** decisão LCPP-Dec está em NP; é NP-difícil via (i) redução do ATSP métrico
(sem precedência, 1 candidato/contorno) e (ii) redução do Sequential Ordering Problem — SOP
(com precedência). Casos tratáveis polinomiais: ordem total $\Pi$ com 1 candidato/contorno;
ordem total com múltiplos candidatos (DP em cadeia); instâncias de tamanho constante.

## Modelo Euleriano com fluxo de commodity única (Seção 4 — o modelo efetivamente proposto)

Reformula o **Cutting Path Determination Problem (CPDP)**: dado grafo completo ponderado
$G=(V,E)$ e arestas obrigatórias $R\subseteq E$, buscar o menor passeio que cobre toda aresta de
$R$ pelo menos uma vez. Lema: nenhuma solução ótima atravessa duas arestas não-obrigatórias
consecutivas (senão substituir por atalho direto não piora, já que $G$ é completo e $d$ é
métrica) — logo toda solução ótima corresponde a *alguma* ordenação de $R$.

Sob a Assumption 1 (toda aresta obrigatória é atravessada no máximo uma vez em cada direção),
o CPDP vira: achar o subgrafo Euleriano de custo mínimo cobrindo toda aresta obrigatória em
pelo menos uma orientação — equivalente a achar o menor conjunto de arcos extra que torna o
grafo fortemente conexo e admite circuito Euleriano.

**MILP:**
- Variáveis: $y_{uv}\in\{0,1\}$ (arco selecionado); $f_{uv}\ge0$ (fluxo de conectividade).
- Objetivo: $\min \sum w_{uv} y_{uv}$.
- **Balanço Euleriano:** $\sum_u y_{uv} = \sum_w y_{vw}\ \forall v$ (grau de entrada = saída).
- **Cobertura:** $y_{uv}+y_{vu}\ge 1\ \forall \{u,v\}\in R$.
- **Fluxo enraizado em $r$:** origem do fluxo em $r$ = grau de saída selecionado de $r$;
  conservação em todo $v\ne r$; capacidade $0\le f_{uv}\le M y_{uv}$.
- Root $r$ = posição de origem da máquina (tipicamente $(0,0)$); variante com depósito fixa
  início/fim em $h$ com uma restrição extra de ativação.
- Essa formulação de fluxo evita as inequações de corte exponenciais tradicionais
  (subtour elimination), dando relaxação linear mais forte e polinomial em tamanho.

## Estratégia híbrida proposta (Seção 5) — pipeline de 3 fases

**Objetivo de design:** (G1) escalar a dezenas de milhares de contornos; (G2) factibilidade
por construção (precedência/regras tecnológicas); (G3) explorar a estrutura de quase-métrica
de Chebyshev ponderada.

- **Fase 1 — Decomposição espacial (QuadTree):** particiona recursivamente o bounding box em
  coordenadas escaladas $T(x,y)=(x/v_x, y/v_y)$; folha é admissível se tem ≤ $N_{max}$
  contornos ou fica abaixo de $\delta_{min}$. Buracos ficam com o polígono externo quando
  possível; se um buraco cruza fronteira de folha, propaga-se uma aresta de precedência
  entre folhas. Defaults: $N_{max}\in[16,64]$; em conjuntos densos, folhas viram clusters via
  BFS até $N_{cluster}\in[128,512]$.
- **Fase 2 — Grafo de proximidade (KD-tree em espaço escalado):** um nó por contorno (ou por
  candidato $S_i$); peso = Chebyshev ponderada no espaço escalado; KD-tree sobre coordenadas
  escaladas suporta consultas $L_\infty$ nativamente (splits eixo-alinhados); $k$-NN esparso,
  $k\in[8,32]$ (tipicamente 8–16 intra-cluster, 4–8 inter-cluster). Refinamento opcional:
  distância polígono-a-polígono via amostragem de pontos de contorno ($|S^*(i)|\in[8,24]$).
- **Fase 3 — Geração hierárquica do caminho (backbone MST + DFS ciente de precedência):**
  MST do grafo esparso via Kruskal/Prim; raiz = nó mais próximo da origem da máquina;
  DFS visita apenas filhos *elegíveis* (todos os predecessores em $\Pi$ já cortados); pula
  inelegíveis e retrocede quando todos inelegíveis; *splice* opcional via aresta cruzada para
  o nó elegível mais próximo fora do conjunto de filhos atual (não viola $\Pi$, reduz
  deslocamento). Movimentos locais finais: 2-opt, Or-opt, *precedence-aware swap*
  (checados em O(1) via bitset de alcançabilidade), orçamento $I\in[64,256]$.

**Complexidade (Tabela 2 do artigo):**

| Fase | Operação | Tempo | Memória |
|---|---|---|---|
| P1 | QuadTree | $O(n\log n)$ | $O(n)$ |
| P1 | Clustering de folhas | $O(n)$ | $O(n)$ |
| P2 | KD-tree | $O(n\log n)$ | $O(n)$ |
| P2 | k-NN (todos os nós) | $O(kn\log n)$ | $O(kn)$ |
| P2† | Refinamento poligonal (opcional) | $O(m\log m)$ | $O(m)$ |
| P3 | MST (Kruskal/Prim) | $O(\vert E\vert\log n)$ | $O(\vert E\vert)$ |
| P3 | DFS ciente de elegibilidade | $O(\vert E\vert)$ | $O(n)$ |
| P3 | Movimentos locais (2-opt/Or-opt) | $O(I\cdot\vert E\vert^2)$ (limitado) | $O(n)$ |

**Garantias formais (sob simplificações S1–S4: 1 candidato/contorno, sem transições
proibidas, sem precedência, métrica Chebyshev ponderada):**
- **Prop. 1 (metricidade):** $d_\infty^{(w)}$ é métrica simétrica; equivalente a $\Vert T(p)-T(q)\Vert_\infty$ em coordenadas escaladas.
- **Lema 1 (cota inferior MST):** $MST(G) \le OPT$.
- **Prop. 2 (aproximação fator 2):** DFS pré-ordem do MST + shortcutting dá tour $\le 2\cdot OPT$
  (argumento clássico da árvore duplicada).
- **Prop. 3 (factibilidade com precedência):** a política DFS por conjunto elegível sempre
  retorna tour $\Pi$-factível; a garantia de fator constante não necessariamente se mantém em
  geral com precedência (o problema se relaciona ao SOP), mas o backbone MST ainda suprime
  deslocamentos longos.

## Resultados empíricos (Seção 7)

**Ambiente:** MacBook Pro (Apple M4, 10 cores, 16GB RAM), macOS Sequoia 15.4.1, Python 3.12.7,
Shapely + NetworkX + SciPy, tie-breaking determinístico.

**Datasets:** classes Connected (C) e Separated (S) de Amaro2023 (25+25 instâncias),
comparadas contra o melhor FO reportado por Amaro2023 entre todos os métodos deles
(BRKGA, e-BRKGA, ABRKGA, e-ABRKGA).

**Resumo agregado:**

| Classe | N | Wins | Ties | Losses | GAP médio | GAP mediano | Tempo mediano | Tempo máx |
|---|---|---|---|---|---|---|---|---|
| Connected (C) | 25 | 10 (40%) | 7 (28%) | 8 (32%) | 0.8% | 0.0% | 0.044s | 2.607s |
| Separated (S) | 25 | 11 (44%) | 14 (56%) | 0 (0%) | 1.8% | 0.0% | 0.025s | 1.441s |

**Maiores ganhos:** `trousers` (+14%, C e S), `inst_art_01_26pol_hole` (+11% C / +8% S),
`blaz3` (+3%), `shapes4` (+3%). **Maiores perdas:** `dighe2` (−7% em C), pequenas perdas de
−1% em instâncias muito pequenas. Comparado a Amaro2023 (100–4000+s de runtime), o método
proposto é 2-3 ordens de magnitude mais rápido (pior caso 2.61s C / 1.44s S).

Tabelas completas por instância (FO, tempo, GAP) para as 25 conectadas e 25 separadas foram
preservadas no `.tex` original antes da exclusão — se precisar dos números por instância,
avise que posso extrair de outro lugar ou você pode checar se ainda tem uma cópia do PDF
(`LaserCutting___EJOR.pdf`, mantido em `docs/`).

## O estudo de ablação de 332 instâncias — achado mais importante para a reescrita

Esta é provavelmente a parte mais valiosa a preservar, porque tem uma descoberta sutil que
fortalece a conclusão central do artigo (heurística construtiva já é ótimo local).

**Composição do pool de 332 instâncias:**

| Tipo | Fonte | Layouts | Instâncias |
|---|---|---|---|
| Literatura | Amaro2023 (C+S) | 25+25 | 50 |
| Sintética composicional | `art_1`–`art_25` × {regular, irregular, hole} × {pack, sep} | 25×3 | 150 |
| Sintética inspirada na literatura | 33 layouts conhecidos × {base, mod} × {pack, sep} | 33×2 | 132 |
| **Total** | | | **332** |

(33 layouts: albano, blaz1-3, dagli, dighe1-2, fu, han family, jakobs1-2, jotika family, mao,
marques, poly1a–poly5b, shapes0-1, shirts, swim, trousers — regeneradas para o pipeline, não
as instâncias literais publicadas; variante `_mod` tem composição poligonal alterada, ex.
`blaz`=195 segmentos vs `blaz_mod`=244.)

**5 operadores de refinamento pós-construção testados** (cada um ataca uma de 4 decisões
estruturais D1–D4 da construção: D1 raiz do MST, D2 ordem de visita dos filhos, D3 vértice de
entrada/saída de cada polígono, D4 a própria árvore geradora usada como backbone):

| Operador | Classificação | Alvo | Baseline | Refinado |
|---|---|---|---|---|
| Enumeração de raiz | Enumeração exaustiva | D1 | $O(N)$ | $O(N\times R)$ |
| Enumeração de ordem dos filhos | Enumeração exaustiva | D2 | $O(F\log F)$/nó | $O(F!)$/nó |
| 2-opt sobre ordem dos filhos | Busca local | D2 | $O(F\log F)$/nó | $O(F^2)$/nó |
| Enumeração de vértice inicial | Enumeração exaustiva | D3 | $O(V)$/polígono | $O(V\times R)$/polígono |
| Edge-swap sobre backbone MST | Busca local | D4 | $O(E\log E)$ | $O(E_{mst}E_g R)$ |

($R$ = custo de um passe completo de reconstrução-da-árvore-e-corte.)

**Tabela de ablação (resultado principal, 332 instâncias, orçamento de tempo = 5× o tempo do
baseline):**

| Variante | N válidas | FO média | Tempo médio (s) | ΔFO médio (%) | Melhorou | Empatou | Piorou |
|---|---|---|---|---|---|---|---|
| Original (baseline) | 332/332 | 2541.96 | 0.071 | — | — | — | — |
| Enum. de raiz | 332/332 | 2541.96 | 3.381 | −5.1e-6 | 6 | 326 | 0 |
| Enum. ordem dos filhos | 332/332 | 2541.96 | 2.783 | 0.0 | 0 | 332 | 0 |
| 2-opt sobre filhos | 332/332 | 2541.96 | 2.196 | 0.0 | 0 | 332 | 0 |
| Enum. vértice inicial | 332/332 | 2542.02 | 0.498 | +5.8e-5 | 13 | 140 | 179 |
| Edge-swap (MST)† | 96/332 | 103.81 | 6.662 | −1.2e-4 | 46 | 50 | 0 |

† completa dentro do orçamento em só 96/332 instâncias (as outras 236 excedem o orçamento;
acima de N≈25 polígonos, o edge-swap nunca termina a tempo — ver tabela de timeout no capítulo
companion). Estatísticas de FO dessa linha restritas ao subconjunto de 96.

**Achado principal:** nenhum dos 5 operadores muda a FO média em mais de 1.2e-4 pontos
percentuais — ordens de magnitude abaixo dos ganhos de até 14% da heurística construtiva sobre
Amaro2023. Dois operadores (ordem dos filhos, 2-opt sobre filhos) dão exatamente **zero**
mudança em todas as 332 instâncias.

### O achado mais sutil: o contador de melhorias do edge-swap é sempre zero

Do capítulo companion (`refinements_dissertation.tex`), a descoberta mais interessante:

O contador interno `edge_swap_improvements` (incrementado toda vez que a busca local aceita um
swap de aresta que melhora) é **exatamente zero** nas 96 instâncias completadas — mesmo que
46 dessas 96 mostrem FO melhor que o baseline. A explicação: o operador de edge-swap constrói
o MST inicial sobre o **grafo completo** $G_{full}$ (todos os pares, $\binom{N}{2}$ arestas),
não sobre o grafo esparso $k$-NN $G$ usado pelo baseline e pelos outros 4 operadores. Como
$MST(G_{full})$ já é ótimo global em peso de aresta, a busca local subsequente (que tenta trocas
de aresta única) nunca encontra uma troca que melhore — está buscando a partir de um ponto que já
é ótimo local nessa vizinhança. Logo, **toda** a diferença de FO reportada nessa linha da tabela
vem de usar o MST do grafo completo em vez do MST esparso (uma escolha de construção de grafo),
e **nada** vem da busca local em si (que contribui zero movimentos aceitos).

Isso na verdade **fortalece** a conclusão central: mesmo o operador mais caro (93× o tempo do
baseline) não contribui com nenhuma melhoria genuína de busca local — o "efeito" observado é um
artefato de comparação MST-esparso vs. MST-completo, não uma vizinhança de busca local realmente
mais rica.

**Conclusão da ablação:** a heurística construtiva já é, para fins práticos, um ótimo local em
relação a toda vizinhança de refinamento testada. Nenhum desses mecanismos foi adotado no
método final; esforço algorítmico deveria ser direcionado a decisões estruturais de design
(não a polimento pós-construção) ou a vizinhanças compostas não testadas aqui (busca simultânea
raiz+ordem, Or-3-opt cruzando múltiplos ramos do MST).

## Conclusão e direções futuras (do artigo)

**Por que o design híbrido funciona:** (1) coordenadas escaladas transformam Chebyshev
ponderada em $L_\infty$ simples, preservando desigualdade triangular; (2) QuadTree + KNN
suprimem interações $O(n^2)$; (3) backbone MST minimiza deslocamentos longos por construção;
DFS ciente de precedência preserva factibilidade; movimentos locais recuperam a folga residual.

**Limitações:** (i) cadeias de precedência rígidas (largura grande da ordem parcial) restringem
a liberdade do DFS; (ii) distâncias polígono-a-polígono por amostragem podem precisar de mais
densidade em geometrias de alta curvatura.

**Direções futuras listadas no artigo:**
1. Modelos de tempo de voo com aceleração/jerk (mantendo $c_{ij}$ como oráculo convexo).
2. Integrar seleção nativa de GTSP (alternar escolha de representante e roteamento sobre MST).
3. Parâmetros KNN/MST adaptativos guiados por densidade/curvatura, com análise de *stretch*.
4. Generalizar para múltiplas cabeças/troca de ferramenta (DFS ciente de precedência generaliza
   para travessias multi-raiz).
5. Fortalecer a teoria sob precedência (condições estruturais como largura limitada, DAGs em
   camadas que recuperem garantias de fator constante).
6. Incorporar restrições térmicas/colisão via oráculos aprendidos ou baseados em física —
   virando um controlador de horizonte rolante compatível com firmware CNC moderno.

**Do capítulo companion, extensões adicionais sugeridas:**
- Instrumentar valores de FO "quase-lá" para swaps de edge-swap rejeitados (distinguir as duas
  explicações do porquê a busca local nunca dispara).
- Re-rodar edge-swap com arestas candidatas restritas a um grafo maior-mas-ainda-esparso (não
  o grafo completo) para separar a questão de escalabilidade da questão de escolha de grafo.
- Testar vizinhanças compostas que perturbem mais de uma decisão estrutural (D1–D4)
  simultaneamente, mas ainda permitindo atribuição por mecanismo (diferente do `all_variants`).

## Ligação com o `Contexto.txt` (próximo passo)

O `Contexto.txt` (em `docs/Contexto.txt`) traça pontes entre o LCPP e: (i) Rectilinear
TSP / equivalência Chebyshev↔Manhattan via rotação 45°; (ii) Hierarchical Chinese Postman
Problem (HCPP) — aplicação direta a "torch cutting"; (iii) Rural Postman Problem (RPP) via
Rodrigues & Soeiro (2012), que já formula corte como RPP (sem precedência); (iv) a tese de que
o LCPP é a interseção entre HCPP (arc routing com precedência) e PCGTSP (node routing com
precedência) — um triângulo LCPP↔HCPP↔PCGTSP que, segundo a pesquisa já feita, **nenhum
trabalho anterior estabeleceu explicitamente**. Isso é candidato a uma proposição nova de
1-2 linhas na seção de definição do problema da próxima versão do artigo, e o gap identificado
aqui (motivação = "o problema foi formulação nossa e as instâncias foram criadas pela gente")
é exatamente o que este mapeamento HCPP/RPP/PCGTSP busca resolver: ancorar o LCPP em estados da
arte de problemas correlatos, com instâncias já usadas por essa literatura (GTSP-LIB, GTSP+-LIB,
PCGTSPLIB), que agora estão catalogadas em `instances/external/`.
