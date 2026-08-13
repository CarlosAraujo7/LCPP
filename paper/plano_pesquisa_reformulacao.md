# Plano de reformulação do LCPP — fundamentação em PCGTSP/HCPP/RPP

Documento de trabalho para discussão. Baseado na leitura do PDF atual
(`LaserCutting___EJOR.pdf`, versão de 24/07/2026, 31 páginas, autores incluindo
Carlos Vinicio Dantas Araújo) e em pesquisa bibliográfica dedicada sobre PCGTSP,
HCPP e RPP. Não executei nada disso ainda — é a proposta para você revisar.

## 1. Resposta à pergunta central: a conexão com PCGTSP é real?

**Sim, e é mais forte e mais concreta do que a pesquisa anterior (Contexto.txt) sugeria.**
Existe uma linha de pesquisa inteira, de um grupo russo (Ural Federal University /
Krasovskii Institute — Khachay, Petunin, Chentsov, Kudriavtsev, Ukolov), que:

1. Formalizou o **PCGTSP** (Precedence-Constrained GTSP) como problema — Salman,
   Ekstedt & Damaschke, *Operations Research Letters* (2020) — combinando GTSP +
   Sequential Ordering Problem (SOP). Criaram também a **PCGTSPLIB**, biblioteca
   pública derivada da SOPLIB, hoje o único benchmark público de PCGTSP.
2. Publicaram avanços de branch-and-cut/polyhedral **na própria EJOR**: Khachay et
   al., "Precedence constrained generalized traveling salesman problem: Polyhedral
   study, formulations, and branch-and-cut algorithm" (EJOR, 2023). Isso é
   especialmente relevante porque é o **mesmo periódico** para o qual estamos
   submetendo.
3. Criaram o **PCGLNS**, o primeiro heurístico para PCGTSP (extensão do GLNS de
   Smith & Imeson), código aberto: https://github.com/AndreiKud/PCGLNS
4. **E já aplicaram isso a um problema de corte**: Petunin, Khachay, Ukolov &
   Chentsov, "Using PCGTSP Algorithm for Solving Generalized Segment Continuous
   Cutting Problem" (IFAC-PapersOnLine, 2022), com continuação em Petunin & Ukolov,
   "Iterative Algorithm for the Generalized Segmental Continuous Cutting Problem
   with Optimization Time Constraint" (2024). O GSCCP (Generalized Segment
   Continuous Cutting Problem) é, na prática, **o mesmo problema que o nosso LCPP**
   — corte de layouts 2D aninhados via CNC — modelado pelo mesmo grupo desde ~2015
   (Petunin & Chentsov, "megalópolis" + programação dinâmica) até a versão PCGTSP
   atual.

**Implicação direta:** o "gap" identificado pelo seu orientador (o LCPP está
"isolado") é real, mas o remédio não é só citar HCPP/RPP em uma frase — é
**engajar diretamente com essa linhagem GSCCP/PCGTSP**, que resolve essencialmente
o mesmo problema, com uma abordagem exata/DP muito mais pesada computacionalmente.
Isso muda a moldura do artigo: em vez de "nós inventamos uma heurística híbrida
para um problema isolado", a nova moldura é "o LCPP é uma especialização
geométrica do PCGTSP; os métodos exatos/DP existentes para PCGTSP (branch-and-cut,
branch-and-bound+DP) escalam a dezenas de grupos; nossa heurística geométrica
escala a milhares de contornos em milissegundos — e ainda conseguimos usar o
PCGLNS (o único heurístico genérico para PCGTSP) como baseline direto."

### E o lado RPP/HCPP do Contexto.txt?

Também real, e **parcialmente já citado** no artigo atual sem ser explorado:
- Silva, Oliveira, Oliveira & Toledo (2019), já citado no artigo (`Silva et al.,
  2019`), resolve o CPDP **exatamente via RPP** (e via TSP), com o approach RPP
  resolvendo instâncias de mais de 2000 arestas em menos de 1h. Ou seja, a ponte
  "corte = RPP" já está na nossa própria lista de referências — só não foi
  conectada explicitamente à hierarquia buraco-antes-do-externo (HCPP).
- Rodrigues & Soeiro Ferreira (2012), também já citado, formula corte como RPP
  (sem hierarquia) resolvido por algoritmos meméticos.
- HCPP propriamente dito (Chinese Postman com precedência entre classes de
  arestas) tem aplicação documentada a "torch cutting" desde Dror et al. (1987);
  survey moderno de complexidade em Gutin/coautores (arXiv, ~2020-2021, "the
  slightest disorder makes it hard").
- Eapen & Heckendorn (2021, IJAMT) trazem uma 3/2-aproximação (algoritmo MASTRI)
  para o CPDP em *partial cutting* — mais um ponto de comparação teórico para a
  nossa própria garantia de fator-2.

**Conclusão da Fase 1:** dá para escrever uma proposição rigorosa "LCPP se encaixa
como caso particular de PCGTSP (node routing) e, por dualidade, de HCPP (arc
routing), com RPP como o caso sem precedência de ambos" — mas ela precisa
**citar e diferenciar explicitamente** GSCCP/PCGTSP (Petunin/Khachay/Chentsov) e
RPP-exato (Silva et al. 2019), não só mencionar HCPP en passant.

## 2. O que precisa ser lido a fundo antes de qualquer redação (Fase 0)

Ainda só tenho resumos/abstracts destes textos (busca web, sem acesso ao PDF
completo). Antes de reformular a seção de related work, precisamos conseguir o
texto completo de pelo menos:

1. Salman, Ekstedt & Damaschke (2020) — definição formal do PCGTSP + PCGTSPLIB.
2. Khachay et al. (2023, EJOR) — polyhedral/branch-and-cut. **Prioridade alta**:
   é EJOR, pode ser revisor/leitura obrigatória do nosso próprio artigo.
3. Petunin, Khachay, Ukolov & Chentsov (2022) — GSCCP via PCGTSP. **Prioridade
   máxima**: é o prior work mais próximo em aplicação.
4. Petunin & Ukolov (2024) — versão mais recente do GSCCP.
5. Silva et al. (2019) — já citado, mas reler focando especificamente em como
   eles tratam (ou não) buracos/hierarquia na formulação RPP.

Ação concreta: buscar acesso institucional (capes/periódicos, ResearchGate
request, ou contato direto com os autores) para esses 5 textos.

## 3. Fundamentação teórica proposta (Fase 2 — o que muda na Seção 2/3 do artigo)

- Nova subseção na revisão de literatura (Seção 2): "GTSP-based and precedence-
  based reformulations", cobrindo PCGTSP (Salman et al. 2020; Khachay et al. 2023),
  PCGLNS, e o GSCCP (Petunin et al. 2022/2024) lado a lado com o RPP-exato (Silva
  et al. 2019) e o HCPP (Dror et al. 1987; Ghiani & Improta 2000).
- Na Seção 3 (Problem Definition), adicionar uma proposição curta (1-2 parágrafos,
  não um resultado central) mostrando formalmente que o LCPP, sob a formulação de
  grafo já existente na Seção 4 (fluxo Euleriano), é uma instância de PCGTSP
  quando discretizamos pontos de perfuração (já fazemos isso — Seção 3.4 "GTSP
  View") e de HCPP quando vista como arc routing sobre os mesmos contornos.
  Isso formaliza o "triângulo" LCPP↔PCGTSP↔HCPP que o Contexto.txt propôs, mas
  agora ancorado em citações concretas em vez de ser uma observação isolada.

## 4. Comparação com métodos e SOTA de PCGTSP/HCPP/RPP (Fase 3)

Duas direções de comparação, ambas viáveis:

**(A) Rodar solvers genéricos nas nossas próprias 332 instâncias.**
Como já construímos o grafo completo + esparso + precedência (holes) para cada
instância (é o que `heuristic/` e `ablation_study/` já fazem internamente),
exportar esse grafo no formato PCGTSP/PCGTSPLIB é direto. Aí rodamos:
- **PCGLNS** (heurístico, código aberto) — comparação heurístico-vs-heurístico
  direta: FO e tempo em cada uma das 332 instâncias.
- O branch-and-cut/branch-and-bound+DP de Khachay/Petunin, se código estiver
  disponível — provavelmente só viável nas instâncias pequenas (a literatura
  reporta ótimo em minutos até ~26 grupos, até 24h para ~50 grupos densos) — dá
  para usar como **certificado de otimalidade** nas menores das nossas 332
  instâncias, fortalecendo a alegação "a heurística já é ótimo local" com
  "e é ótimo global comprovado nas instâncias pequenas".

**(B) Rodar nosso motor de roteamento nas instâncias públicas de PCGTSP/GTSP.**
- **PCGTSPLIB** (derivada da SOPLIB, ~40 instâncias, só 12 resolvidas
  provadamente ótimas na literatura) — testar nosso pipeline (adaptado para
  grafo abstrato, sem geometria) contra os resultados publicados. Isso é o que
  mais diretamente responde "como nossa heurística se compara ao estado da arte
  desses outros problemas", já que aqui *eles* são o benchmark de referência.
- **GTSP-LIB / GTSP+-LIB** (já catalogadas em `instances/external/`) — sem
  precedência, mas servem para comparar contra GLNS/GLKH (os solvers GTSP de
  referência) numa versão simplificada (Π=∅) do nosso motor.

**Risco técnico a validar cedo:** GLNS/PCGLNS são escritos em Julia (a julgar
pela origem acadêmica — mesmo grupo de Waterloo do GTSP+-LIB que já baixamos).
Precisamos confirmar linguagem/dependências antes de prometer rodar isso.

## 5. Testar nas novas instâncias obtidas (Fase 4)

- **PCGTSPLIB**: ainda não baixamos — é a lacuna mais importante a fechar agora
  (provavelmente distribuída junto ao repositório do PCGLNS ou como material
  suplementar de Salman et al. 2020).
- **GTSP-LIB (88) / GTSP+-LIB (79)**: já em `instances/external/`, prontas,
  mas sem parser no código atual — precisa de um loader novo (formato TSPLIB /
  `.gtsp`/`.soln`), diferente do parser de segmentos que já temos.
- **Set1_ESICUP**: ainda compactado (decisão sua de não extrair antes) — só
  entra em jogo se decidirmos ampliar o conjunto de 50 instâncias de literatura
  além do que Junior et al. (2023) já usa.
- **zhang2024_test (6 instâncias .pack)**: formato próprio do capsule Zhang2024;
  converter para nosso formato de segmentos é um trabalho pequeno e específico.

## 6. Ablação adicional necessária (Fase 5)

Além da ablação de 332 instâncias já feita (refinamentos pós-construção), a
nova frente de comparação abre pelo menos 3 ablações novas:
1. **Heurístico vs. heurístico** (nosso motor vs. PCGLNS) nas 332 instâncias —
   mesma metodologia da tabela atual (FO, tempo, gap), trocando o "baseline" por
   PCGLNS em vez de comparar variantes internas.
2. **Heurístico vs. exato** nas instâncias pequenas da PCGTSPLIB — gap para o
   ótimo comprovado, não só para outro heurístico.
3. **Sensibilidade à densidade de precedência** — já que a literatura de PCGTSP
   reporta que o custo exato explode especificamente com precedência densa;
   vale medir se nosso heurístico degrada de forma diferente (ou não) conforme
   a "largura" do DAG de precedência cresce (parcialmente já tocado no artigo
   atual, Seção de limitações, mas nunca medido isoladamente).

## 7. Reescrita do artigo (Fase 6) — o que muda concretamente

- Seção 2 (Literature Review): nova subseção GTSP/PCGTSP, como descrito acima.
- Seção 3 (Problem Definition): proposição do "triângulo" LCPP-PCGTSP-HCPP.
- Nova seção de resultados (após a Seção 7 atual): comparação com PCGLNS e com
  os resultados publicados de PCGTSPLIB.
- Seção de Conclusão: reposicionar a contribuição como "primeira instanciação
  geométrica de larga escala do PCGTSP com garantias formais e heurística
  sub-segundo", em vez de "método isolado para corte a laser".
- **Ponto de atenção editorial:** como Khachay et al. (2023) publicou o avanço
  polyhedral do PCGTSP na própria EJOR, é bem possível que um dos revisores do
  nosso artigo conheça ou seja desse grupo. Engajar com essa literatura de forma
  direta e generosa (não só uma citação de compromisso) é tanto uma questão de
  rigor quanto uma proteção contra revisão hostil.

## 8. Ordem de execução sugerida

1. Conseguir e ler os 5 textos da Fase 0 (prioridade: Petunin et al. 2022 e
   Khachay et al. 2023 EJOR).
2. Confirmar viabilidade técnica do PCGLNS (linguagem, dependências, formato
   de entrada) e localizar/baixar a PCGTSPLIB.
3. Escrever a proposição formal LCPP↔PCGTSP↔HCPP (Fase 2) — isso é barato e já
   pode começar em paralelo à Fase 0/1.
4. Construir o conversor grafo-nosso → formato PCGTSP (habilita tanto rodar
   PCGLNS nas nossas instâncias quanto validar a proposição formal na prática).
5. Rodar as comparações da Fase 3 (heurístico-vs-heurístico primeiro, é mais
   rápido; exato-vs-heurístico depois, nas instâncias pequenas).
6. Escrever o parser para GTSP-LIB/GTSP+-LIB/PCGTSPLIB e rodar Fase 4.
7. Consolidar tudo nas ablações da Fase 5 e reescrever o artigo (Fase 6).

## 9. Atualização 29/07/2026 — decisões do Carlos e progresso

**Decisões:**
1. Sem risco de sobreposição — seguimos engajando com Khachay/Petunin/Chentsov
   normalmente (citar e comparar), sem necessidade de contato prévio.
2. Sem prazo curto — escopo completo aprovado, incluindo tentar rodar o PCGLNS de
   verdade (não só citar números publicados).
3. Set1_ESICUP extraído e comparado com as instâncias homônimas — ver
   `instances/CATALOGO.md`, seção "Verificação de proveniência". Resumo: `blaz1`,
   `blaz2`, `blaz3`, `fu` e `trousers` em `original/separated/` são **exatamente**
   as peças do catálogo bruto ESICUP (100% de casamento geométrico, verificado por
   assinatura de forma invariante a rotação/translação/reflexão/escala); `albano` e
   `shapes2/shapes4` em `original/` **não batem** com os arquivos brutos que temos
   (ou vieram pré-processados de outra fonte, ou o `SHAPES.zip` não contém
   especificamente as variantes shapes2/shapes4 que usamos). Em `generated/`,
   `albano`, `mao`, `marques` e `swim` são 100% fiéis ao catálogo; os demais têm
   60–92% de casamento; **todo `_mod` testado deu 0%**, confirmando que é alteração
   geométrica deliberada, não uma cópia com ajustes. Os zips do Set1_ESICUP foram
   removidos após extração (redundantes, mesma política já aplicada ao GTSP_LIB/
   GTSP+-LIB). `BALDACCI` (12 subcasos, indústria de couro, formato `.cmp` próprio)
   ficou disponível mas sem uso hoje — sem contraparte de mesmo nome no projeto.

**Progresso na Fase 0 (leitura dos 5 textos-chave):**
- Confirmei via busca e via página institucional da UrFU o abstract completo e a
  ficha bibliográfica exata de Petunin, Khachay, Ukolov & Chentsov (2022),
  *IFAC-PapersOnLine* 55(10), 578–583, DOI 10.1016/j.ifacol.2022.09.456 (aberto
  via ScienceDirect em tese — não consegui abrir o PDF completo nesta sessão).
- Não consegui puxar o texto completo de Khachay et al. (2023, EJOR) nem dos
  demais — ScienceDirect não retornou conteúdo navegável para nenhum deles nesta
  sessão (provavelmente exige acesso institucional/CAPES). **Ação sugerida:**
  você puxar esses 5 PDFs via o portal de periódicos da sua universidade — tenho
  o título/DOI exato de cada um pronto para busca direta.

**Progresso na viabilidade técnica do PCGLNS:**
- Confirmado: GLNS (a base do PCGLNS) é **Julia** — pacote `GLNS.jl` de Stephen L.
  Smith (github.com/stephenlsmith/GLNS.jl), o mesmo autor da GTSP+-LIB que já
  temos. PCGLNS (github.com/AndreiKud/PCGLNS) estende esse pacote para
  precedência, e o próprio repositório parece já empacotar as instâncias da
  PCGTSPLIB — economiza a etapa de "achar onde baixar a PCGTSPLIB" separadamente.
- Encontrei também github.com/EnsignDaniels/BnC ("Source files for Branch-and-Cut
  for PCGTSP"), que muito provavelmente é o código do próprio Khachay et al.
  (2023, EJOR) — outra peça direta para a comparação exata-vs-heurístico.
- Não consegui abrir nenhum dos dois repositórios nesta sessão (timeout no
  fetch, duas tentativas) — preciso tentar de novo numa próxima sessão, ou você
  pode abrir os links diretamente e me passar o conteúdo do README se for mais
  rápido. Vamos precisar de um ambiente Julia no sandbox para rodar qualquer um
  dos dois.

**Próximo passo concreto:** com PCGTSPLIB provavelmente já dentro do repositório
do PCGLNS, o caminho mais rápido é: (1) conseguir acessar os dois repositórios
GitHub (nova tentativa ou você mandando o conteúdo), (2) instalar Julia no
sandbox e tentar rodar o PCGLNS numa instância de exemplo da PCGTSPLIB para
validar o formato de entrada/saída, (3) só depois começar o conversor
grafo-nosso → PCGTSP.

## 10. Atualização 29/07/2026 (contínuo) — repositórios, Julia, e a questão Python×Julia

**Decisão de escopo:** as 50 instâncias "originais" (benchmark de literatura,
Amaro2023) ficam em **standby**. Todo o trabalho de comparação com
PCGTSP/HCPP/RPP daqui em diante usa exclusivamente as instâncias **novas**:
`external/GTSP_LIB/`, `external/GTSPPLUS_LIB/`, `external/zhang2024_test/` e,
agora, a **PCGTSPLIB real** (ver abaixo — veio junto do repositório do PCGLNS).
As 282 sintéticas (`generated/`) continuam disponíveis se necessário, mas não
são o foco. Isso não desfaz nada do que já existe — é só uma reordenação de
prioridade para a fase de comparação externa.

**Os dois repositórios foram acessados** (via `git clone`, depois que
`web_fetch` deu timeout uma terceira vez — mesmo domínio GitHub, ferramenta
técnica padrão, sem burlar nenhuma restrição de conteúdo):

- **`AndreiKud/PCGLNS`** (Kuryavtsev & Khachay): confirma que **já traz embutidas**
  `PCGTSPLIB/` (formato `.pcgtsp`, 39 instâncias — ESC*, br17, ft53, ft70,
  kro124p, p43, prob, rbg*), `PCGLNS_PCGTSP/`+`PCGLNS_SOP/` (mesmas instâncias já
  convertidas para o formato de entrada do solver) e ainda `SOPLIB/`+`GTSPLIB/`
  (as bibliotecas-base de onde a PCGTSPLIB foi derivada, ~170 instâncias TSP/GTSP
  clássicas). Ou seja: **não precisamos mais caçar onde baixar a PCGTSPLIB** — já
  está aqui, pronta para uso.
- **`EnsignDaniels/BnC`**: código do branch-and-cut de Khachay et al. (2023, EJOR)
  — três formulações (`src_MTZ`, `src_MTZ-DL`, `src_SARIN`/Sarin), todo em
  **Python**, mas dependente de `gurobipy` (Gurobi — solver comercial, precisa de
  licença) e `networkx`. Contém também uma cópia do PCGLNS (`Release/PCGLNS/`).

**Achado metodologicamente importante:** o próprio grupo de pesquisa, ao
precisar rodar BnC (Python) e PCGLNS (Julia) juntos, **não reimplementou nada
entre linguagens**. O arquivo `heuristicHelper.py` do BnC chama o PCGLNS via
`subprocess.run(["julia", "runPCGLNS.jl", ...])`, escreve a instância em disco
no formato `.pcglns` e lê de volta o resultado (`.PCGLNS.res`) como texto puro
(`parseResult`, parseando linhas tipo `Tour Cost:`/`Tour:`). É exatamente o
padrão "ponte via subprocesso + arquivo texto" que eu já tinha cogitado como
alternativa — e agora tenho evidência direta de que é o que os próprios autores
do PCGTSP fazem na prática, não é gambiarra minha.

**Julia instalado e PCGLNS validado de ponta a ponta:**
- Julia 1.12 (versão default do instalador oficial) **trava** rodando o PCGLNS
  (`GC error (probable corruption)`, crash na JIT/compilador) — incompatibilidade
  genuína com código escrito para Julia antigo (~1.0–1.6), não é limitação de
  memória do sandbox.
- Instalei **Julia 1.6 LTS** em paralelo (via `juliaup add 1.6`, comando
  `julia +1.6`) — com essa versão o PCGLNS **roda perfeitamente**, sem instalar
  nenhum pacote extra (o `Project.toml` do PCGLNS não declara nenhuma dependência
  além de `Random`, que é biblioteca padrão do Julia).
- Teste de validação: `PCGTSPLIB/ESC07` (39 vértices, 8 grupos) resolvido em
  1.26s, custo de tour 1730, tour viável confirmado (`Tour is Feasible? : true`).
  O arquivo de saída bate exatamente com o formato que `heuristicHelper.py` do
  BnC espera ler — confirma que dá para reusar a mesma convenção de I/O do grupo
  original em vez de inventar uma nova.

**Minha recomendação sobre a pergunta Python × Julia:**

Acho que a alternativa mais honesta **não é** portar nossa heurística Python
para Julia, nem reimplementar o PCGLNS em Python — é manter os dois na
linguagem nativa de cada um (heurística nossa em Python, PCGLNS em Julia via
subprocesso, exatamente como o BnC já faz) e resolver a "honestidade" pela
**metodologia de relato**, não pela linguagem de implementação:

1. **Comparação primária: qualidade de solução (custo do tour / FO).** Isso é
   100% independente de linguagem — é a métrica que mais importa num artigo de
   heurística, e já é como o artigo atual compara com os baselines GA/BRKGA de
   Amaro2023 (que também não estão em Python, pelo que vi no PDF).
2. **Tempo de execução: relatado, mas com ressalva explícita de cross-language**,
   na mesma linha que o artigo já faz hoje — ordem de grandeza, não comparação
   ponto a ponto. Dá pra reforçar isso com um micro-benchmark de referência
   (ex.: um loop numérico simples cronometrado nas duas linguagens no mesmo
   sandbox) só pra dar ao leitor uma noção do fator de conversão JIT-vs-CPython,
   sem fingir que isso resolve o problema — só documenta a limitação de forma
   transparente.
3. **Por quê não portar nada:** os dois sentidos de port têm o mesmo risco —
   qualquer reimplementação (heurística → Julia, ou PCGLNS → Python) pode
   divergir sutilmente do original (regras de desempate, ordem de iteração,
   atualização de pesos adaptativos no ALNS) e aí você não estaria mais
   comparando os dois métodos — estaria comparando sua reimplementação contra
   você mesmo. Isso é pior para a honestidade do resultado do que a assimetria
   de linguagem, que é uma limitação conhecida e aceita na literatura de
   metaheurísticas.
4. **Se ainda assim quiser unificar a linguagem**, portar o **PCGLNS para Python**
   é a direção de menor risco das duas: são 2.622 linhas Julia, zero dependência
   externa (só `Random` da stdlib) — código autocontido e algorítmico. Portar
   nossa heurística para Julia seria bem mais arriscado (depende de
   NumPy/SciPy/Shapely para QuadTree, KD-tree/KNN, geometria de polígonos —
   precisaria reconstruir ou trocar todas essas peças por equivalentes Julia,
   com chance real de mudar comportamento numérico/desempate). Mas meu
   conselho é não fazer nenhum dos dois a menos que você veja um motivo
   específico que eu não esteja enxergando.

**Próximo passo concreto** (assumindo que você concorda com a recomendação
acima): construir o conversor grafo-nosso → `.pcglns`, rodar o PCGLNS nas
instâncias da PCGTSPLIB real (39 instâncias) e nas nossas instâncias novas
convertidas, e montar a tabela comparativa de qualidade de solução.

## 11. Achado 29/07/2026 — gap de precedência furo↔contorno externo (documentado, não corrigido)

**Decisão do Carlos:** documentar como limitação conhecida por ora; não alterar
o código da heurística agora; seguir direto para o conversor PCGTSP. Registro
abaixo o achado completo para retomar depois, se/quando decidir corrigir.

**O achado:** a heurística atualmente em uso (`ablation_study/src/heuristic_core.py`,
a mesma por trás dos resultados do artigo) **não garante** a precedência formal
Π ("furo antes do contorno externo que o contém") descrita na Seção 3 (definição
de Π) e na Seção 5/Fase 3 do artigo ("DFS visita apenas filhos elegíveis...").

**Causa raiz (confirmada por leitura de código, duas camadas):**
1. `ablation_study/src/data/load_instances.py::_segments_to_polygons` reconstrói
   **todo** contorno fechado (lista de segmentos) como um `Polygon` shapely
   "chato" e independente — nunca como `Polygon(exterior, holes=[...])`. Ou
   seja, mesmo quando um contorno está geometricamente aninhado dentro de
   outro (caso das instâncias `_hole`), essa relação pai/furo **não é
   capturada em nenhum lugar da estrutura de dados** — os dois contornos
   entram no pipeline como polígonos irmãos, sem tag de parentesco.
2. Consequentemente, `tratar_furos()` (que só extrai furos via `p.interiors`,
   populado nativamente pelo shapely) **nunca dispara** para nenhuma
   instância carregada deste jeito — é código morto na prática. E nada em
   `run_heuristic`/`caminha_arvore_com_ordem`/`construir_grafo_mst*`/
   `escolher_raiz_nearest`/`enumerar_raiz` verifica elegibilidade ou ordem de
   precedência — a ordem de corte entre um contorno aninhado e seu "pai"
   geométrico é decidida **inteiramente** por qual dos dois vira nó mais
   próximo da raiz na MST (uma decisão puramente geométrica, sem noção de
   Π), ao contrário do que a Seção 5 do artigo descreve.

**Evidência empírica** (script `verificar_precedencia.py`, detecção de
aninhamento via `Polygon.covers()` do shapely sobre a lista pós-QuadTree,
comparando a posição no `caminho` final do último corte do furo vs. o
primeiro corte do "pai"):

| Instância | Pares furo→pai verificados | Violações | Taxa |
|---|---|---|---|
| `generated/art_10_hole_sep.txt` | 11 | 11 | **100%** |
| `original/separated/instance_artificial_01_26pol_hole.txt` (a mesma do resultado **+11%** relatado no artigo) | 40 | 25 | **62,5%** |

A taxa não é 100% nos dois casos (na segunda instância, 15/40 pares deram OK)
— o que **confirma** que não há nenhuma lógica proposital em jogo: é
acidente geométrico de qual nó a MST elege como ancestral. Mesmo padrão,
resultado arbitrário.

**Por que isso importa (para retomar no futuro):**
- É uma lacuna entre o que o artigo formaliza (Prop. 3, "factibilidade com
  precedência") e o que o código de fato garante hoje. Vale suavizar a
  redação da Prop. 3 na próxima revisão do texto (de garantia formal para
  "observação empírica, sem garantia" ou similar), já que por ora não foi
  corrigido.
- Afeta diretamente a comparação com PCGLNS (Seção 10): o PCGLNS resolve
  PCGTSP, onde Π é restrição rígida — toda solução que ele devolve é
  Π-factível por construção. Nossa heurística, por ora, não tem essa garantia.
  **Ação combinada com o Carlos:** ao montar a tabela comparativa de
  qualidade de solução (próximo passo), reportar também a taxa de
  factibilidade-Π das soluções da nossa heurística nas instâncias com furo,
  para que a comparação de FO não esconda essa assimetria.
- Conserto proposto, se/quando retomado: (i) detectar aninhamento via
  `Polygon.covers()` (mesma lógica do script de verificação) logo após o
  QuadTree, gerando o DAG Π real; (ii) trocar a ordenação de filhos por uma
  versão "elegibilidade-consciente" (só visita filho se todos os
  predecessores em Π já foram cortados; pula e retrocede como a Seção 5 já
  descreve); (iii) medir o custo em FO de garantir corretude (nova variante
  de ablação) nas instâncias `_hole`; (iv) reverificar 0 violações.

## 12. Primeira comparação real heurística×PCGLNS (29/07/2026) — conversor construído e testado

**Feito:** `pcgtsp_comparison/converter.py` implementa a redução completa
LCPP→PCGTSP (grupos = contornos após o mesmo pré-processamento da heurística;
cidades candidatas = vértices de cada contorno; custo = Chebyshev escalado
10×; precedência Π detectada via contenção geométrica real —
`Polygon.covers`; grupo inicial = contorno mais próximo da origem **que não
participe de nenhum par de precedência**, para evitar um artefato de
linearização de ciclo descoberto durante o teste — ver comentário no código).
`pcgtsp_comparison/run_comparison.py` roda nossa heurística (config
`original`, igual ao artigo) e o PCGLNS (via subprocess, Julia 1.6) na MESMA
instância convertida, reconverte o custo do PCGLNS para a mesma unidade de FO
(`tour_cost/10/v_air + tempo_de_corte_fixo`), e verifica precedência nos dois
lados de forma independente (lendo o `.tour` final, não confiando só no
"Tour is Feasible" do solver).

Ferramentas de terceiro copiadas para `external_tools/` (ver README lá — só
o essencial, ~38 MB, não o clone completo de ~450 MB).

**Resultado em 14 instâncias de `generated/`** (amostra: `art_1`/`art_5`/`art_10`
× regular/irregular/hole, `fu`/`blaz`/`mao`/`trousers`/`trousers_mod`/
`shapes0`/`jakobs1`/`dighe2`, todas `_sep` + `fu_pack`; CSV completo em
`pcgtsp_comparison/results/comparacao_pcglns_consolidado.csv`):

- **Qualidade de solução: nossa heurística venceu em 14/14 instâncias.**
  Gap médio +2,66% (PCGLNS pior), variando de +0,52% a +11,75% — ou seja, o
  PCGLNS (LNS genérico para PCGTSP, sem nenhum conhecimento geométrico do
  problema) fica sistematicamente um pouco atrás da nossa heurística
  (que explora a estrutura espacial via QuadTree/MST/Chebyshev
  diretamente). **Este é um resultado favorável forte para o artigo** — mostra
  que a especialização geométrica da nossa heurística tem valor mensurável
  frente ao estado da arte genérico de PCGTSP, não é só "mais uma heurística".
- **Precedência: confirma o achado da Seção 11 em escala.** Nas 3 instâncias
  com furos testadas (`art_1_hole`, `art_5_hole`, `art_10_hole`; 40 pares
  furo→pai no total), nossa heurística violou **100% (40/40)**, enquanto o
  PCGLNS respeitou **100% (0/40 violações)** — esperado, já que PCGTSP tem Π
  como restrição rígida por construção. Reforça que, para as instâncias com
  furo, a comparação de FO acima é "nossa heurística (mais rápida, melhor FO,
  mas hoje sem garantia de factibilidade) vs. PCGLNS (um pouco pior em FO, mas
  sempre factível)" — a assimetria certa a reportar honestamente no artigo,
  como já registrado na Seção 11.

**O que falta para fechar esta frente:**
1. Rodar o conjunto completo (as 282 de `generated/`, não só a amostra de 14) —
   a amostra já demonstra o padrão, mas o artigo vai precisar do conjunto
   inteiro para uma tabela agregada por família (regular/irregular/hole ×
   pack/sep) com médias e desvios.
2. Direção inversa: rodar nossa heurística nas instâncias PCGTSPLIB reais
   (`external_tools/pcglns/PCGTSPLIB/`) — exige adaptar a heurística para
   consumir uma matriz de distância abstrata direto (sem QuadTree geométrico,
   já que PCGTSPLIB não tem coordenadas 2D, só a matriz de custos), ainda não
   feito.
3. Comparar tempo de execução com a ressalva cross-language já combinada
   (Seção 10) — os tempos brutos já estão no CSV (`our_time_s`,
   `pcglns_solver_time_s`), só falta a tabela com a ressalva redigida.

## 13. Correção da precedência (29/07/2026) — implementada, medida, e decomposta

A pedido do Carlos: corrigido o gap da Seção 11 (mantendo a versão original
intacta e funcional para comparação lado a lado, não apagada). Em
`ablation_study/src/heuristic_core.py`:

- **Detecção real de Π**: `_detectar_precedencia()` (contenção geométrica via
  `Polygon.covers`, mesma lógica de `verificar_precedencia.py`/`converter.py`).
- **Nova config `enforce_precedence: bool`** (default `False` = comportamento
  ORIGINAL, sem garantia -- preservado 100% intacto, nada foi removido).
  Quando `True`, usa `cortar_arvore_com_precedencia`.
- **Implementação:** a primeira tentativa (recursiva, "forçar visita ao
  predecessor pendente onde quer que esteja na árvore", preservando o estilo
  interleaved/oportunista do original) causou **recursão infinita** sempre
  que um furo era ancestral do próprio pai na árvore da MST -- não é caso
  raro (testado: comum quando um único contorno tem vários furos, ex. 15
  furos num nó só de `instance_artificial_01_26pol_hole`). Reformulada como
  **ordenação sequencial**: ordem-base = DFS pré-ordem da árvore (mesma
  localidade espacial do MST), corrigida por ponto-fixo para respeitar Π
  (`_ordem_respeitando_precedencia`), depois `cortar_por_ordem_sequencial`
  visita cada contorno por completo, em bloco, na ordem final -- sem
  interleaving, o que torna a garantia de Π trivial por construção (cada
  contorno vira um bloco contíguo no caminho).

**Achado principal — decomposição do "custo da correção"** (script
`testar_decomposicao.py`, 6 instâncias incluindo a de +11% do artigo):
o custo de trocar de estilo de roteamento (interleaved→sequencial) domina
quase todo o delta de FO; o custo **incremental** de garantir Π por cima
disso é quase nulo:

| Instância | Π pares | Δ estilo (seq. sem Π vs. original) | Δ Π (incremental) | Δ total |
|---|---|---|---|---|
| art_1_regular_sep (sem furo) | 0 | +1,74% | +0,00% | +1,74% |
| fu_sep (sem furo) | 0 | +1,37% | +0,00% | +1,37% |
| art_1_hole_sep | 18 | +1,71% | +0,00% | +1,71% |
| art_5_hole_sep | 11 | +1,69% | +0,07% | +1,77% |
| art_10_hole_sep | 11 | +1,51% | +0,08% | +1,59% |
| instance_artificial_01_26pol_hole (+11% no artigo) | 40 | +0,88% | +0,19% | +1,07% |

**Leitura para o artigo:** garantir a precedência formal Π custa **quase
nada** (≤0,2% de FO) uma vez que já se está usando roteamento sequencial —
mesmo nas instâncias com dezenas de furos. A maior parte do que se "perde"
ao corrigir o bug vem de abrir mão do truque de interleaving oportunista do
traversal original (que já não garantia nada mesmo), não da restrição de
precedência em si. Isso é uma notícia boa: a correção de corretude é
essencialmente gratuita.

**Validação em escala** (`validar_todas_hole.py`, as 50 instâncias
`art_1`-`art_25` × hole × {pack, sep} de `generated/`): **653 pares Π
verificados, 5 violações residuais (0,77%), todas em arquivos `_pack`**
(5 de 25 arquivos pack, 1 violação isolada cada; as 25 instâncias `_sep`
correspondentes deram **0 violações, 100% limpo**). Diagnosticado a causa
raiz da minoria residual: em layouts `_pack` (peças encostadas), arestas
compartilhadas entre polígonos vizinhos podem confundir a atribuição
segmento→polígono da MINHA verificação (mesma ambiguidade documentada em
`instances/CATALOGO.md` para o script de proveniência ESICUP -- não é uma
falha nova). Confirmado matematicamente que `cortar_por_ordem_sequencial`
não pode gerar interleaving (cada contorno é um bloco contíguo no caminho),
então qualquer violação real exigiria uma ordem inválida -- e a ordem em si
foi conferida diretamente (sem depender de atribuição de segmento) e está
sempre correta no caso testado. Recomendação: para relatar no artigo, usar
os resultados `_sep` como o número definitivo (100% limpo), citando o
detalhe de `_pack` como limitação de verificação conhecida, não de método.

**Scripts de teste** (ainda em `/tmp`/outputs de sessão, não copiados para o
projeto ainda -- avisar se quiser que sejam movidos para dentro do projeto,
ex. `ablation_study/tests/`): `testar_correcao.py`, `testar_decomposicao.py`,
`validar_todas_hole.py`.

## 14. Comparação de 3 vias nas instâncias com furo — atualiza a leitura da Seção 12

Com a correção da Seção 13 pronta, reroda a comparação da Seção 12 nas
instâncias com furo, agora em **3 vias** (script
`pcgtsp_comparison/comparacao_tres_vias.py`): nossa heurística ORIGINAL (sem
garantia de Π), nossa heurística CORRIGIDA (com garantia de Π) e PCGLNS
(garante Π por construção, é PCGTSP de verdade).

| Instância | A) Original (viol.) | B) Corrigida (viol.) | C) PCGLNS (viol.) | B vs A | C vs B |
|---|---|---|---|---|---|
| art_1_hole_sep | 327,36 (18/18) | 332,96 (0/18) | 329,58 (0/18) | +1,71% | **-1,02%** |
| art_5_hole_sep | 223,87 (11/11) | 227,83 (0/11) | 225,36 (0/11) | +1,77% | **-1,08%** |
| art_10_hole_sep | 209,20 (11/11) | 212,52 (0/11) | 210,65 (0/11) | +1,59% | **-0,88%** |

**Isso revisa a leitura da Seção 12 para os casos com furo.** O "14/14"
vitórias da nossa heurística ali comparava a versão SEM garantia de Π (mais
rápida, mas fazendo um corte que nem sempre é fisicamente executável) contra
o PCGLNS (que sempre entrega solução Π-factível). Não era uma comparação
justa nesses casos. **Quando as duas garantem Π** (comparação B vs. C, a
correta), o **PCGLNS fica ligeiramente melhor** nas 3 instâncias com furo
testadas até agora (~0,9-1,1%) -- o inverso do que a Seção 12 sugeria para
esses casos. Nas instâncias SEM furo (a maioria da amostra da Seção 12:
`fu`, `blaz`, `mao`, `trousers`, `shapes0`, `jakobs1`, `dighe2`, `art_1_
regular/irregular`), a comparação original (A vs. C) já era válida (não há
Π ali, `enforce_precedence` não muda nada) -- **essas vitórias continuam de
pé**.

**Conclusão honesta para o artigo:** a especialização geométrica da nossa
heurística supera o PCGLNS quando não há restrição de precedência; quando
há (instâncias com furo), a vantagem desaparece e se inverte ligeiramente
uma vez que ambos os métodos são obrigados a garantir a mesma coisa. Isso é
uma informação valiosa, não um resultado ruim -- mostra exatamente onde a
especialização geométrica ajuda (roteamento espacial livre) e onde ela não
é suficiente sozinha (quando a ordem de corte é additionally restringida).

**Pendente:** rodar essa comparação de 3 vias nas ~47 outras instâncias hole
de `generated/` (`art_2`-`art_25` × hole, exceto 1/5/10 já feitos) para
confirmar se o padrão "PCGLNS ganha por ~1% quando há furo" se mantém em
escala, ou se há instâncias onde nossa versão corrigida ainda vence.

---

## 15. Retomada em 30/07/2026 — Tarefa #27 e investigação do achado da Seção 14

### 15.1 Por que as violações de Π nunca apareceram antes (Tarefa #27)

Busca sistemática (grep) em `ablation_study/*.py`, `ablation_study/src/*.py`
e `ablation_study/analysis/*.py` por termos ligados a checagem de
factibilidade (feasib*, valida*, precedên*, violaç*) não retornou nenhum
resultado. Inspeção de `analyze.py` e do cabeçalho de `all_results.csv`
(colunas: `variant, instance, n_polygons, fo, time_s, timeout,
root_enum_candidates, edge_swap_improvements, edge_swap_evals,
vertex_enum_evals, timestamp`) confirma: nenhuma parte do pipeline de
ablação/relatório jamais checou ou registrou factibilidade de Π. A métrica
FO e todos os relatórios/gráficos gerados a partir dela são cegos a isso —
uma solução que viola furos produz um FO estatisticamente normal,
indistinguível de uma solução correta. Não era um bug raro escapando por
sorte; era um bug 100% presente (Seção 11: em toda instância com furo,
sempre) que nenhuma ferramenta existente tinha como detectar.

### 15.2 Por que a heurística corrigida perde ~1% do PCGLNS nas instâncias com furo?

Hipótese testada: **assimetria de orçamento de tempo.** PCGLNS busca por até
15s (ALNS); nossa heurística corrigida roda em <1s e sem nenhuma busca
local — o branch `enforce_precedence=True` é, por construção (Seção 13),
incompatível com `child_order=permutation/2opt` e
`vertex_strategy=enumerate`, ou seja, produz uma única solução
determinística, sem polimento.

Teste: rodar PCGLNS em `art_1_hole_sep.txt` variando o orçamento
(`max_time`) de 0,5s a 15s (referência: nossa heurística corrigida = 332,96
no mesmo arquivo):

| Orçamento pedido | Tempo real do solver | FO PCGLNS |
|---|---|---|
| 0,5s | 0,99s | 330,88 |
| 1s | 0,95s | 330,76 |
| 3s | 1,91s | 329,58 |
| 8s | 2,29s | 329,58 |
| 15s | 2,56s | 329,58 |

**A hipótese de assimetria de orçamento não se sustenta.** Mesmo no
orçamento mais apertado testado (0,5s pedido, ~1s real de solver), o PCGLNS
já entrega 330,88 — já melhor que nossos 332,96 (0,62% de vantagem só de
largada). O PCGLNS converge ao seu valor final (329,58) por volta de 2s
reais de busca. Dar mais tempo ao PCGLNS não é o que fecha o gap, porque
ele já vence com bem menos tempo do que os 15s usados na Seção 14.

**Causa mais provável (revisada): não é tempo de busca, é ausência de busca
local do nosso lado.** O ALNS do PCGLNS é, por natureza, um algoritmo
iterativo de melhoria (insere/remove/realoca cidades adaptativamente) —
mesmo na configuração "rápida" ele ainda itera e melhora. Já o branch
`enforce_precedence=True` é uma construção de passe único (ordem DFS +
ajuste topológico + corte sequencial em blocos), sem nenhum operador de
melhoria aplicado — diferente dos outros branches da nossa própria
heurística (`child_order=permutation/2opt`, `vertex_strategy=enumerate`),
que já existem no código mas foram explicitamente desligados para o branch
corrigido (Seção 13) por incompatibilidade ainda não resolvida com a
garantia de Π.

Ou seja: a Seção 14 comparou uma versão NOSSA sem nenhum polimento contra
uma versão DELES com busca embutida — não "abordagem geométrica" contra
"ALNS" em igualdade de condições. O resultado "perdemos por ~1%" é
provavelmente um artefato de implementação incompleta, não uma conclusão
sobre o mérito relativo das duas abordagens.

### 15.3 Alternativas de implementação em discussão (decisão pendente do Carlos)

1. Busca local respeitando Π sobre a ordem sequencial — adaptar
   `child_order=2opt`/permutation (ou um Or-opt) para operar sobre a
   `ordem_fix` já topologicamente válida, rejeitando/pulando trocas que
   violariam algum par de precedência. Reaproveita máquina já existente;
   teste mais direto da hipótese da Seção 15.2.
2. Traversal híbrido — preservar o estilo interleaved/oportunista (mais
   eficiente) quando o furo já é descendente direto do pai na árvore
   (maioria empírica dos casos, Seção 13), caindo para o passeio sequencial
   só nos casos realmente problemáticos (furo é ancestral do próprio pai).
   Pode fechar parte do gap sem exigir busca local nova.
3. Aceitar o resultado como está — documentar a limitação como achado
   honesto (especialização geométrica não é suficiente sozinha quando há
   restrição de ordem) e seguir para as Tarefas #26/#22/#23 sem investir
   mais tempo de implementação agora.

**Decisão do Carlos:** implementar as duas (1 e 2) e comparar qual se sai
melhor.

---

## 16. Implementação e teste das duas alternativas (30/07/2026)

### 16.1 Alternativa 1 (`sequential_2opt`) — resultado: ganho desprezível

Implementada em `heuristic_core.py` (`cortar_arvore_com_precedencia_2opt`):
busca local por troca de posição + inversão de segmento sobre a ordem
sequencial já corrigida, rejeitando qualquer movimento que viole algum par
Π antes de pagar o custo de reconstruir o caminho. Testada em
`art_1_hole_sep.txt` (59 polígonos, 18 pares Π) com orçamentos de 5-20s:

| Orçamento | FO | Nº melhorias encontradas |
|---|---|---|
| 5s | 332,963 (= baseline, nenhuma melhoria ainda) | 0 |
| 10s | 332,868 | 1 |
| 20s | 332,859 | 2 |

Cada avaliação de movimento custa ~34ms (reconstrução completa do caminho),
e o espaço de busca é O(n²) — para n=59, uma só varredura completa já leva
dezenas de segundos. Mesmo assim, o ganho encontrado é muito pequeno
(0,03% em 20s) e claramente convergindo para um patamar baixo — não é uma
questão de "precisa de mais tempo", é que trocas de posição/inversão sobre
uma ordem já próxima do ótimo local não têm muito o que melhorar aqui.
**Conclusão: esta alternativa NÃO fecha o gap de ~1% para o PCGLNS.**

Isso é informativo por eliminação: sugere que o problema não está em *qual
ordem visitar os nós*, e sim em outro grau de liberdade — provavelmente a
escolha do vértice de entrada/saída de cada contorno, hoje sempre gulosa
("vértice mais próximo do ponto atual", nunca revisitada) — o mesmo papel
que `vertex_strategy=enumerate` cumpre nos outros branches, também
desligado para `enforce_precedence=True`. Não implementado ainda (não fazia
parte das duas alternativas aprovadas); fica registrado como uma 3ª pista
para investigação futura, se o Carlos quiser.

### 16.2 Alternativa 2 (`hybrid`) — resultado: fecha e reverte o gap, onde se aplica

Implementada (`caminha_arvore_hibrida` + `cortar_arvore_hibrida_precedencia`,
fork de `caminha_arvore_com_ordem`, original 100% intacto). Antes de
implementar, rodado um diagnóstico para checar a premissa original
("furo descendente direto do pai já é seguro no traversal original"):

**A premissa estava ERRADA.** Nas 3 instâncias de referência (art_1/5/10
hole_sep, 40 pares Π), o traversal original viola Π em 100% dos casos,
tanto quando furo é descendente do pai (38/40) quanto quando é ancestral
(2/40) — não existe subconjunto "de graça". A razão estrutural: o traversal
original sempre começa a cortar a própria borda do nó antes de poder
recursar em qualquer filho, então qualquer filho (furo ou não) é sempre
visitado *depois* do primeiro corte do pai — violação automática quando o
filho é o furo. E quando o furo é o ancestral, seu próprio passeio continua
*depois* de recursar no filho (pai), podendo terminar depois dele.

O que a implementação faz, então, é diferente do que a Alternativa 2
originalmente propunha: em vez de "preservar onde já é seguro" (não existe
tal lugar), ela aplica a correção **da forma mais local possível** — apenas
entre o par pai-filho diretamente envolvido em cada violação — via
deslocamento explícito, preservando o estilo interleaved/oportunista
intacto para todo o resto da árvore (ao contrário da versão "sequential",
que reordena a árvore inteira). Funciona quando o par Π é vizinho direto na
árvore (pai é filho de furo, ou furo é filho de pai); quando não é (cadeia
de vários níveis, ou ramos diferentes da árvore), cai com segurança para
`cortar_arvore_com_precedencia` (sequencial global, já validado).

**Resultado nas 3 instâncias de referência** (todos os 40 pares eram
vizinhos diretos aqui — ver Seção 15.4):

| Instância | Sequential (B) | Hybrid (B3) | Δ vs Sequential | PCGLNS (C) | Δ Hybrid vs PCGLNS |
|---|---|---|---|---|---|
| art_1_hole_sep | 332,96 | **329,08** | -1,17% | 329,58 | **-0,15%** |
| art_5_hole_sep | 227,83 | **224,80** | -1,33% | 225,36 | **-0,25%** |
| art_10_hole_sep | 212,52 | **209,95** | -1,21% | 210,65 | **-0,33%** |

Zero violações em todos os casos (verificado independentemente, mesmo
método de checagem usado desde a Seção 13). Tempo de execução: ~0,2-0,5s,
igual ao "sequential" (o mecanismo local não adiciona custo relevante).

**Isso reverte a leitura da Seção 14: nas 3 instâncias testadas, nossa
heurística (variante hybrid) passa a vencer o PCGLNS também nas instâncias
com furo**, e com uma fração do tempo de busca do PCGLNS (~0,3s vs ~2s para
convergir). O que a Seção 14 media era o custo de uma implementação
incompleta (reordenação global desnecessária), não uma limitação real da
especialização geométrica.

### 16.3 Validação em escala (50 instâncias hole de `generated/`)

Rodado `enforce_precedence=True` com `precedence_strategy=hybrid` nas 25
`_sep` + 25 `_pack`, comparando contra `sequential`:

| Conjunto | Pares Π verificados | Violações (ambas variantes) | Δ FO médio (hybrid vs sequential) |
|---|---|---|---|
| `_sep` (25 arquivos) | 338 | 0 | -0,46% (min -1,37%, 10/25 arquivos com ganho) |
| `_pack` (25 arquivos) | 315 | 5 (mesmo artefato de validação já documentado, não é bug novo) | 0,00% (0/25 com ganho) |

Zero violações novas introduzidas pela variante hybrid em qualquer dos 50
arquivos — os 5 "violações" em `_pack` são o mesmo artefato de ambiguidade
de aresta compartilhada já registrado na Seção 13/`CATALOGO.md`, idêntico em
ambas as variantes.

**Por que só 10/25 `_sep` e 0/25 `_pack` ganham:** diagnóstico por par Π
mostrou que a condição "vizinho direto na árvore" só vale para uma fração
dos pares em geral — no `_pack` especialmente, onde os contornos ficam
muito próximos uns dos outros, é comum que a MST conecte um furo a um
contorno vizinho **diferente** do seu pai geométrico real, colocando furo e
pai em **ramos diferentes da árvore** (nem ancestral, nem descendente um do
outro) — nesse caso, a correção local não tem como funcionar sem
reconstruir uma coordenação de ordem entre os dois ramos, o que é
exatamente o problema que a versão "sequential" já resolve (de forma
global, cara). Instâncias com pelo menos 1 par Π "não-vizinho" caem
inteiras para "sequential" no formato atual (tudo ou nada, por segurança) —
mesmo que só 1 dos 20 pares seja problemático.

**Próximo passo natural, não implementado ainda:** em vez de cair para
"sequential" na instância INTEIRA quando há 1 par problemático, cair só
para o(s) par(es)/sub-região(ões) afetado(s), mantendo o mecanismo local
para o resto. Mais trabalho de engenharia (particionar a árvore em
"seguro" vs. "precisa de correção global"), mas o ganho já demonstrado nos
casos 100%-locais (Seção 16.2) sugere que vale a pena.

**Decisão do Carlos:** implementar esse refinamento (recuo parcial) -- ver
Seção 16.5.

### 16.5 Refinamento do hybrid: generalização via LCA + recuo parcial

Implementado (`caminha_arvore_hibrida_lca` + `cortar_arvore_hibrida_precedencia_v2`,
`heuristic_core.py`; a versão só-vizinho-direto de 16.2 continua intacta,
renomeada `precedence_strategy="hybrid_v1"`). Ideia: para cada par
(furo, pai), calcula-se o ancestral comum mais próximo (LCA) na árvore --
isso reduz TODOS os casos (vizinho direto, mesmo ramo a vários níveis, ou
ramos diferentes) a "qual bloco (filho do LCA, ou a própria borda do LCA)
vem antes de qual". Em cada nó, os pares com aquele LCA formam um pequeno
DAG de precedência entre blocos; ordenação topológica dá a sequência de
execução. Ciclo no DAG = contradição genuína entre ramos (ex.: duas
subárvores que precisariam preceder uma à outra simultaneamente) -- só
nesse caso (raro) recua para tratamento sequencial, e **só na subárvore
onde o ciclo ocorre**, não na instância inteira.

**Resultado na validação de 50 instâncias** (mesmo lote da Seção 16.3,
comparando agora sequential vs. hybrid_v1 vs. hybrid/v2):

| Conjunto | Δ médio v1 (vs sequential) | Δ médio v2 (vs sequential) | Arquivos onde v2 melhora sobre v1 |
|---|---|---|---|
| `_sep` (25 arquivos) | -0,46% (10/25 com ganho) | **-1,07%** (min -1,37%) | **25/25** (todos com ganho agora) |
| `_pack` (25 arquivos) | 0,00% (0/25 com ganho) | **-0,90%** (min -1,41%, 1 arquivo +0,002% ~ruído) | **24/25** |

Violações: zero em todos os 50 arquivos para v2, exceto os mesmos 5 `_pack`
com o artefato de validação já conhecido (Seção 13/16.3) -- e destes, v2
reduz para 1/5 (os outros 4 deixam de disparar o artefato, provavelmente
porque a nova estrutura de caminho não aciona mais aquela ambiguidade de
aresta compartilhada; não fiz a re-verificação independente completa desse
1 residual como fiz para os casos da Seção 13, fica registrado como
pendência menor).

**Comparação ampliada contra PCGLNS** (3 instâncias adicionais que só
melhoram com v2, não com v1):

| Instância | hybrid (v2) | PCGLNS | Δ |
|---|---|---|---|
| art_12_hole_sep | 327,20 | 326,93 | +0,08% (PCGLNS um pouco melhor) |
| art_19_hole_sep | 357,77 | 357,90 | -0,04% (praticamente empate) |
| art_9_hole_sep | 161,46 | 161,48 | -0,01% (praticamente empate) |

**Leitura honesta:** nos casos "fáceis" (Π só entre vizinhos diretos na
árvore -- a minoria, 10/25 `_sep`), o hybrid bate o PCGLNS com folga
(-0,15% a -0,33%, Seção 16.2). Nos casos que precisam da generalização via
LCA (a maioria), o resultado fica em **paridade prática** com o PCGLNS
(diferenças de ±0,01-0,08%, dentro do ruído) -- uma melhora enorme frente
ao ~1% de desvantagem da Seção 14, mesmo que não seja mais uma vitória
clara nesses casos específicos. Cobertura do mecanismo local: 49/50
instâncias agora recebem tratamento total ou majoritariamente local (contra
10/50 antes do refinamento desta seção).

---

## 17. Comparação completa nas 282 instâncias de `generated/` (Tarefas #22 e #26)

> **⚠ CORRIGIDO em 31/07/2026 -- ver Seção 19.** Um bug real foi encontrado em
> `converter.py` (`cut_time_fixed` contava arestas compartilhadas entre
> polígonos que se tocam duas vezes). Isso inflava artificialmente o FO do
> PCGLNS nas instâncias `_pack` nomeadas, criando o "achado" de vitórias de
> até -11,8% relatado abaixo -- que era **majoritariamente um artefato**, não
> um efeito geométrico real. A tabela agregada abaixo e o "achado adicional"
> sobre `_pack` ficam mantidos como registro histórico de como o erro foi
> descoberto, mas **os números corretos estão na Seção 19**.

Rodado heurística (hybrid/v2 nas instâncias com furo, configuração padrão
nas demais) contra PCGLNS em **todas as 282 instâncias** de
`instances/generated/` (150 `art_*` regular/irregular/hole + 132 instâncias
nomeadas de proveniência ESICUP × 4 variantes sep/pack/mod_sep/mod_pack).
Zero erros/falhas de execução nas 282. Script e resultados completos:
`pcgtsp_comparison/` (CSV com FO, tempo e delta por instância).

**Resultado agregado:**

| Categoria | n | Δ médio (heurística vs PCGLNS) | Δ mín | Δ máx |
|---|---|---|---|---|
| Geral (282) | 282 | **-1,19%** | -11,82% | +0,92% |
| `regular` (sem furo) | 50 | -0,89% | -1,68% | -0,57% |
| `irregular` (sem furo) | 50 | -0,68% | -0,90% | -0,49% |
| `hole` (com furo, Π) | 50 | -0,08% | -0,63% | +0,92% |
| nomeadas ESICUP | 132 | -1,92% | -11,82% | -0,43% |

Heurística vence em 269/282 (95,4%); PCGLNS vence em 13/282 (4,6%), e
**todas as 13** são instâncias `hole` -- exatamente as que ainda caem no
recuo parcial da Seção 16.5 (nenhuma vitória do PCGLNS fora da categoria
`hole`). Confirma, em escala completa, a leitura da Seção 16: sem
precedência a especialização geométrica vence com folga e de forma muito
consistente (intervalos estreitos); com precedência, o resultado está em
paridade prática, puxado para baixo só pelos casos de conflito genuíno
entre ramos.

**Achado adicional, verificado:** dentro das 132 nomeadas, a variante
`_pack` (sem `_mod`, layout original mais compacto/com contornos se
tocando) se destaca muito: média **-4,43%** (min -11,82%, ex.:
`jakobs1_pack`, `fu_pack`, `han100/120/150_pack`), contra -1,08% nas
variantes `_sep`/`_mod_pack`/`_mod_sep` do mesmo conjunto. **Verificado
que não é artefato de orçamento do PCGLNS** -- re-testado `jakobs1_pack` e
`han100_pack` com orçamento de 20s (vs. 1,5s usado na varredura): PCGLNS
convergiu sozinho em 1,4s e 7,1s respectivamente, resultado praticamente
idêntico ao da varredura rápida. Leitura mais provável: layouts `_pack`
(contornos muito próximos/se tocando) maximizam o número de transições
"de graça" (custo zero) que só a especialização geométrica consegue
explorar diretamente a partir do contato entre polígonos -- a abstração
do PCGTSP (matriz de distância entre pontos candidatos discretizados) não
tem um equivalente direto para isso. **Achado forte para o artigo**: a
vantagem da especialização geométrica é maior justamente no regime mais
realista/relevante para corte a laser de produção (layouts compactos).

---

## 18. Direção inversa: heurística direto em instâncias PCGTSPLIB reais (Tarefa #23)

Implementado `pcgtsp_comparison/heuristica_direta_pcgtsp.py`: adapta o
núcleo da heurística (MST + árvore + garantia de precedência via LCA,
Seção 16.5) para rodar **diretamente** em instâncias reais do PCGTSPLIB
(matriz de distância abstrata entre cidades agrupadas, sem coordenadas 2D
nem conceito de perímetro/corte) -- a direção oposta de tudo que foi feito
até aqui (onde convertíamos NOSSAS instâncias para o formato deles).

Diferença estrutural que simplifica a adaptação: GTSP puro visita **uma
cidade por grupo** (não um perímetro inteiro), então não há "carona"
geométrica a preservar -- o mecanismo de traversal híbrido (razão de ser
das Seções 15-16) não se aplica aqui. O que se reaproveita **diretamente**
de `heuristic_core.py`, sem nenhuma dependência de Shapely: `_calcular_lca`,
`_filho_no_caminho`, `_agrupar_pares_por_lca`, `_ordenar_blocos`,
`_ordem_respeitando_precedencia`. Construído do zero: parser do `.pcglns`,
grafo/MST sobre grupos (peso = menor distância entre cidades candidatas,
ignorando arcos proibidos `-1`), árvore via BFS simples, e escolha gulosa
da cidade representante de cada grupo (mesmo critério de
`cortar_por_ordem_sequencial`: cidade mais próxima da última escolhida).

**Testado nas 33 instâncias reais do PCGTSPLIB**
(`external_tools/pcglns/PCGLNS_PCGTSP/`, incluindo casos com até 5.329
pares de precedência -- `rbg109a`):

| | Resultado |
|---|---|
| Violações de Π | **0/33** (mesmo em `rbg109a`, 5.329 pares) |
| Tempo de execução | sempre < 1s (a maioria < 0,2s) |
| Δ FO vs. PCGLNS (orçamento 3s) | **sempre positivo** -- média +187,6%, mediana +115,5%, min +10,1% (`p43.1`), max +1.302,3% (`ESC47`) |

**Leitura honesta:** o mecanismo de garantia de precedência (LCA) é
robusto e correto em escala real, mesmo em instâncias muito mais
restringidas do que qualquer coisa vista nas instâncias de laser cutting
(milhares de pares vs. dezenas). **Mas a qualidade da solução é
sistematicamente pior que o PCGLNS nessas instâncias -- ao contrário do que
se via na direção original.** Isso é esperado e informativo, não uma
contradição dos achados anteriores: nas instâncias de laser cutting (Seção
17), a construção gulosa (MST + DFS + vizinho mais próximo) funciona bem
porque o layout tem estrutura geométrica real (localidade espacial,
contornos se tocando) que o MST captura diretamente. As instâncias reais do
PCGTSPLIB (derivadas de benchmarks clássicos de roteamento -- `ft70`,
`kro124p`, `rbg109a`, etc.) são desenhadas para serem difíceis para
heurísticas construtivas simples; sem nenhuma busca local ou iterativa (o
que o ALNS do PCGLNS faz por natureza), uma construção gulosa de passe
único fica bem atrás em instâncias sem essa estrutura geométrica
favorável -- um gap de 2-13x frente a um metaheurístico ajustado não é
incomum na literatura de TSP/VRP para esse tipo de comparação.

**Conclusão honesta para o artigo:** a especialização geométrica da nossa
heurística é uma vantagem real e mensurável para o problema de origem
(corte a laser: Seções 12-17), não uma alternativa geral a metaheurísticas
de PCGTSP para matrizes de distância arbitrárias. Isso é, na verdade, uma
delimitação de escopo mais defensável para o artigo: reivindicar
especialização geométrica para LCPP, não desempenho geral em PCGTSP puro.

---

## 19. Manutenção dos métodos (31/07/2026) -- verificação da FO e correção de um bug real

A pedido do Carlos, antes de qualquer trabalho novo: verificação
independente de que a FO está sendo calculada corretamente **nas duas
direções** (LCPP→PCGTSP→PCGLNS, Seções 12-17; e PCGTSPLIB→heurística direta,
Seção 18), antes de considerar melhorias de busca local.

### 19.1 Metodologia de verificação

Não bastou reler o código -- cada verificação recomputou a FO **de forma
independente**, a partir dos dados brutos, e comparou:

1. **Consistência interna da nossa heurística**: `calcular_fo(caminho)` deve
   ser exatamente igual a `soma(segmentos 'c')/v_cut + soma(segmentos
   'd')/v_air`, calculado diretamente do `caminho` retornado. ✅ Bate em
   todas as instâncias testadas (diff ~1e-14, ruído de ponto flutuante).
2. **`cut_time_fixed` vs. FO real da heurística**: o termo fixo de tempo de
   corte usado na fórmula de conversão do PCGLNS (`converter.py`) deveria
   ser idêntico à soma dos segmentos 'c' que a heurística realmente produz.
   ❌ **Não batia** em instâncias com polígonos que se tocam -- ver 19.2.
3. **Round-trip do tour do PCGLNS**: para 2 instâncias convertidas por nós
   (`art_1_hole_sep`, `jakobs1_pack`) e 3 instâncias reais do PCGTSPLIB
   (`ESC07`, `br17.10`, `kro124p.1`), o "Tour Cost" que o PCGLNS reporta foi
   recalculado de forma independente (soma bruta da matriz de distância ao
   longo do tour que o próprio PCGLNS devolveu, sem usar nenhuma função
   nossa de parsing). ✅ Bate exatamente (diff 0,000000) em todos os casos --
   confirma que nosso parsing do stdout do PCGLNS e a extração do tour estão
   corretos.
4. **FO da heurística direta em PCGTSPLIB** (Seção 18): mesma verificação de
   round-trip, para o tour que a NOSSA heurística direta escolhe. ✅ Bate
   exatamente em todos os 3 casos testados.

### 19.2 Bug encontrado e corrigido: `cut_time_fixed` contava arestas compartilhadas duas vezes

`converter.py` computava `cut_time_fixed` somando o perímetro de CADA
polígono independentemente. Quando dois polígonos se TOCAM (aresta
coincidente -- comum em layouts `_pack` reais, onde peças são encaixadas
lado a lado para economizar material), essa aresta compartilhada era
contada **duas vezes** (uma por polígono). A nossa própria heurística
(`calcular_fo`, via `reclassificar_tags`) já deduplicava corretamente --
uma parede compartilhada só é cortada (tag 'c') na primeira vez que
aparece. Ou seja, `cut_time_fixed` **superestimava** o custo fixo de corte
exatamente nas instâncias com bordas compartilhadas, inflando artificialmente
`fo_pcglns` (Seções 12-17) -- nunca afetou a FO da nossa própria heurística,
só o lado da comparação com o PCGLNS.

Descoberto ao verificar manualmente `jakobs1_pack.txt`: `cut_time_fixed`
(bugado) = 24,54 vs. soma real dos segmentos 'c' da heurística = 21,72 --
13% de inflação, na MESMA magnitude do "achado" de -11,8% relatado na Seção
17 para essa instância (não é coincidência).

**Corrigido**: `cut_time_fixed` agora deduplica arestas por chave canônica
(mesmo critério de `heuristic_core.reclassificar_tags`), somando cada
segmento físico uma única vez.

**Escopo do bug** (escaneado nas 282 instâncias): afeta especificamente
instâncias com polígonos que se tocam --

| Categoria | Afetadas | Inflação típica |
|---|---|---|
| `regular`/`irregular` (sintéticas `art_`) | 4/150, marginal | 0,2-0,9% |
| `hole` (sintéticas `art_`) | 0/50 | -- |
| nomeadas ESICUP `_pack` (não-mod) | ~30/33 | **5-13%** |
| nomeadas ESICUP `_sep`/`_mod_*` | algumas, menor | 0,2-6% |

As instâncias usadas nas Seções 12-16 (`art_1/5/10_hole_sep` etc., todas
`_sep`) não têm bordas compartilhadas -- **os achados dessas seções
permanecem válidos, sem alteração**. A Seção 18 (heurística direta em
PCGTSPLIB) nunca usa `cut_time_fixed` -- **também não precisou de correção**
(confirmado pela verificação #4 acima).

### 19.3 Números corrigidos (substituem a Seção 17)

Re-rodado com o conversor corrigido nas 132 instâncias nomeadas (as únicas
com correção material); `regular`/`irregular`/`hole` mantidos da Seção 17
(diferença desprezível, não re-rodados):

| Categoria | n | Δ médio (corrigido) | Δ mín | Δ máx |
|---|---|---|---|---|
| **Geral (282)** | 282 | **-0,66%** (era -1,19%) | -1,68% | +0,92% |
| `regular` | 50 | -0,89% | -1,68% | -0,57% |
| `irregular` | 50 | -0,68% | -0,90% | -0,49% |
| `hole` | 50 | -0,08% | -0,63% | +0,92% |
| nomeadas ESICUP | 132 | **-0,78%** (era -1,92%) | -1,20% | -0,35% |

Heurística ainda vence em 269/282 (95,4%) -- taxa de vitória **não muda**,
só a magnitude. **O "achado adicional" da Seção 17 (vantagem de -4,43% em
layouts `_pack`, chegando a -11,8%) NÃO se sustenta** -- corrigido, `_pack`
nomeado fica em -0,70%, estatisticamente igual ao resto (-0,81%). Não há
mais diferença sistemática entre `_pack` e `_sep`/`_mod_*` depois da
correção -- ambos ficam no mesmo intervalo estreito (~-0,35% a -1,2%) visto
em `regular`/`irregular`.

**Conclusão honesta revisada**: a vantagem da especialização geométrica é
**consistente e modesta** (~0,5-1%) em todas as categorias sem restrição de
precedência -- inclusive em layouts compactos/reais --, não dramaticamente
maior em layouts `_pack`. É um resultado menos vistoso que o da Seção 17,
mas é o correto, e ainda é uma vitória sólida e uniforme em 95,4% das
instâncias testadas. CSV corrigido:
`pcgtsp_comparison/comparacao_nomeadas_corrigida.csv`.

### 19.4 Próximo passo: busca local (discussão em andamento)

Com a FO verificada e corrigida dos dois lados, a próxima etapa (pedida
pelo Carlos) é avaliar como incorporar busca local à heurística -- ver
discussão a seguir na conversa (ainda não registrada em seção própria neste
documento no momento desta escrita).

### 16.4 Conclusão honesta para o artigo (revisa a Seção 14)

A especialização geométrica da nossa heurística **não perde** para o
PCGLNS de forma inerente quando há precedência — o resultado da Seção 14
media uma implementação incompleta (correção via reordenação global,
sacrificando toda a eficiência oportunista da árvore para garantir Π em
toda parte, mesmo onde não era necessário). Uma correção mais cirúrgica
(Alternativa 2, "hybrid") já reverte o resultado nos casos onde os pares Π
são estruturalmente simples (vizinhos diretos na árvore), batendo o PCGLNS
por ~0,15-0,33% com uma fração do tempo de busca. Para os casos
estruturalmente mais complexos (pares Π cruzando ramos da árvore — comum em
layouts `_pack`), o gap da Seção 14 provavelmente ainda se sustenta com a
implementação atual — não foi fechado, mas também não foi re-testado contra
o PCGLNS ainda (só comparado contra "sequential" mesmo). Fica como
pendência natural se o Carlos quiser aprofundar antes de escrever isso no
artigo.

---

## 20. Segunda rodada de verificação: o gap de +188% na Seção 18 é real? (31/07/2026)

Carlos questionou se o gap de +187,6% médio da Seção 18 (PCGTSPLIB real) não
seria grande demais, e se as 13 instâncias `hole` onde o PCGLNS ganha (Seção
19.3, dataset próprio) seriam "as mesmas" que sofrem esse gap gigante. Não
são. São dois conjuntos de instâncias completamente disjuntos, em direções
opostas da comparação:

| | Seção 19.3 (13 losses) | Seção 18 (33 losses) |
|---|---|---|
| Direção | nossas instâncias → PCGTSP → PCGLNS | PCGTSPLIB real → nossa heurística direto |
| Instâncias | `art_11_hole_sep`, `art_1_hole_pack`, ... (todas `art_*_hole_*`, geradas por nós) | `ESC07`, `br17.10`, `ft53.1`, `kro124p.1`, `p43.1`, `prob.42`, `rbg048a`, `ry48p.1`, ... (benchmarks clássicos, não geradas por nós) |
| Magnitude do gap | +0,005% a +0,924% (perto de empate) | +10,1% a +1302,3% (médio +187,6%) |
| Natureza da matriz | geométrica euclidiana/Chebyshev (sempre métrica) | matriz TSPLIB abstrata, com arcos `-1` (proibidos) e assimetrias |

Zero sobreposição entre os dois conjuntos. Não há relação causal entre eles.

### 20.1 Verificações adicionais feitas (a pedido do Carlos)

1. **Determinismo/reprodutibilidade**: `resolver_direto` foi rodado 4x seguidas
   e depois de novo do zero para 11 instâncias (`br17.10`, `br17.12`, `p43.2-4`,
   `ft53.1-4`, `ry48p.1`, `kro124p.2`) — bate exatamente com o CSV já
   reportado, todas as vezes. Não há aleatoriedade escondida.
2. **Arcos "grátis" indevidos**: auditei `escolher_cidades_e_fo` procurando o
   caso em que todos os candidatos de um grupo têm arco proibido (`-1`) a
   partir da cidade atual — nesse caso o código trata o custo como 0 (bug
   potencial, subestimaria nossa FO). Instrumentei as 33 instâncias reais:
   **0 ocorrências em todas elas**. Não é o que está acontecendo.
3. **Julia direto, sem o wrapper Python**: rodei `runPCGLNS.jl` manualmente via
   bash (sem passar pelo `run_pcglns` do Python) em `ESC07.pcglns`, 15s de
   orçamento. Resultado: `Tour Cost = 1730`, idêntico ao que o wrapper já
   reportava no CSV. Confirma que o parsing do "Tour Cost" está correto.
4. **Orçamento de tempo do PCGLNS**: testei `kro124p.1` (maior instância, 514
   cidades) com 35s de orçamento em vez dos ~2,8s originais. O PCGLNS mal
   melhorou: `33.464 → 32.927` (-1,6%), e como nossa FO não muda, o gap
   **piora** ligeiramente (95,5% → 98,7%) em vez de melhorar. Ou seja, o
   PCGLNS já estava praticamente convergido com pouco tempo nessas instâncias
   — não é um caso de "demos pouco tempo pro solver e por isso ele parece
   melhor do que é". Se algo, mais tempo pra ele só aumenta o gap.
5. **A matriz é métrica?** Esta é a explicação estrutural. Testei simetria e
   desigualdade triangular nas matrizes reais:

   | Instância | % pares assimétricos | % triângulos que violam desigualdade triangular |
   |---|---|---|
   | ESC07 | 70,9% | 18,8% |
   | br17.10 | 45,2% | 18,9% |
   | kro124p.1 | 98,7% | 5,1% |

   As matrizes do PCGTSPLIB real **não são métricas** (nem simétricas, nem
   respeitam a desigualdade triangular). Nossas instâncias próprias, ao
   contrário, são **sempre** distância Chebyshev sobre coordenadas 2D reais —
   logo sempre métricas, por construção.

### 20.2 Por que isso explica o gap (e por que não é bug)

Nossa heurística direta (Tarefa #23) constrói o tour via MST-sobre-grupos +
pré-ordem da árvore + escolha gulosa de cidade. Esse tipo de construção (MST
+ passeio em pré-ordem) só tem **garantia de aproximação** (fator ~2 do
ótimo) quando a matriz de distância é métrica -- é a base clássica do
algoritmo de aproximação 2x para TSP euclidiano. Sem desigualdade
triangular, essa garantia simplesmente não existe: o "atalho" que a MST
assume que existe entre dois nós quaisquer pode não valer, e a construção
pode ficar arbitrariamente longe do ótimo. O PCGLNS, por ser uma
metaheurística (ALNS) que itera sobre o espaço de soluções sem depender de
nenhuma suposição de metricidade, não sofre dessa limitação.

Ou seja: o gap de +187,6% é **real, reproduzível e estruturalmente
esperado** -- não é bug, não é falta de orçamento de tempo pro PCGLNS, não
tem relação com as 13 instâncias `hole` da Seção 19.3. É o preço de usar uma
heurística construtiva simples (sem busca local) fora do domínio em que ela
foi desenhada para funcionar bem (geometria 2D real, sempre métrica).

**Conclusão para o artigo**: a Seção 18 não deve ser enquadrada como "nossa
heurística compete com o PCGLNS em benchmarks abstratos" -- ela nunca foi
desenhada pra isso, e não é essa a alegação do artigo. O ponto da Seção 18 é
outro: mesmo saindo do domínio geométrico, o mecanismo de precedência
(LCA, Seção 16.5) continua correto (0 violações em todas as 33 instâncias,
até 5.329 pares Π em `rbg109a`) -- é uma prova de robustez estrutural do
mecanismo, não uma tentativa de vencer o PCGLNS em terreno que não é nosso.
Fechar esse gap de FO exigiria construir uma metaheurística geral pra PCGTSP
abstrato -- um programa de pesquisa diferente do deste artigo.

---

## 21. Busca local nas 33 instâncias PCGTSPLIB reais (31/07/2026)

Carlos pediu pra investir em busca local justamente nas 33 PCGTSPLIB reais
(gap grande), ciente do aviso da Seção 20 de que isso não seria trivial de
fechar. Implementados dois movimentos, atuando sobre a ORDEM DOS GRUPOS
(que já respeita Π via LCA -- nunca é alterada de forma que viole isso) e
alternando com uma re-otimização exata da cidade representante de cada
grupo:

1. **Seleção exata de cidade via DP** (`dp_selecao_cidade.py`): dado a ordem
   de grupos fixa, escolher a cidade de cada grupo é um shortest-path em
   grafo em camadas (exceto pelo fechamento do ciclo, resolvido iterando
   sobre as poucas candidatas da primeira posição). Substitui a escolha
   gulosa atual por uma ótima *para aquela ordem*. Ganho médio sozinho:
   **2,14%** sobre o guloso (0,72% a 6,45%) -- confirma que a ordem de
   grupos, não a escolha de cidade, é o principal fator do gap.
2. **Or-opt + 2-opt sobre a ordem de grupos** (`or_opt_grupos.py`,
   `two_opt_grupos.py`): Or-opt realoca um grupo por vez; 2-opt inverte
   segmentos. Ambos checam factibilidade de Π via `_ordem_e_factivel`
   (reaproveitada de `heuristic_core.py`) antes de aceitar qualquer
   movimento. 2-opt clássico foi adaptado pra matriz **assimétrica** (Seção
   20confirmou 45-99% dos pares assimétricos): recalcula o custo do
   segmento inteiro invertido, não usa o atalho O(1) que só vale para TSP
   simétrico.

### 21.1 Bug encontrado e corrigido durante a própria implementação

Antes de reportar qualquer número, rodei a mesma verificação independente da
Seção 19/20 (reconstruir o FO por soma bruta da matriz ao longo do tour
final, fora do código da heurística) -- e ela pegou um bug real: a primeira
versão do Or-opt calculava o ganho de um movimento por *subtração*
(`custo_insere - custo_remove`), o que é inseguro quando arcos proibidos
(`-1` → `INF`) entram na conta (`INF - INF` ou `finito - INF` produz
resultados que parecem uma melhora gigante, mas na verdade escondem um arco
proibido). Isso permitiu que a busca aceitasse ordens de grupo sem NENHUMA
realização de custo finito -- e a escolha gulosa de cidade (fallback
silencioso da DP nesse caso) tratava o fechamento do ciclo como custo 0 em
vez de sinalizar inviabilidade. Um teste inicial (antes da correção) chegou
a reportar 3/33 vitórias e -187,6%→-33,3% de gap médio -- número que eu
quase repassei ao Carlos antes de rodar a verificação independente.

Corrigido descartando explicitamente qualquer candidato que crie uma aresta
nova com custo `INF`, tanto no Or-opt quanto no 2-opt (que tinha um segundo
bug relacionado: tratava a ordem como uma lista linear em vez de um ciclo,
deixando a aresta de wrap-around de fora da conta quando o segmento tocava a
ponta do array). Depois da correção, a função de seleção de cidade (DP) foi
endurecida pra levantar erro explícito em vez de cair no fallback guloso
silencioso, caso isso volte a acontecer.

### 21.2 Resultado final (verificado, 33/33 instâncias, 0 divergências)

| | guloso puro (Seção 18) | com busca local |
|---|---|---|
| Gap médio vs. PCGLNS | +187,6% | **+36,1%** |
| Gap mediano | -- | +20,7% |
| Gap mínimo | +10,1% (p43.1) | **-3,7%** (ESC07, vitória) |
| Gap máximo | +1302,3% (ESC47) | +189,4% (p43.3) |
| Vitórias | 0/33 | 1/33 (ESC07) |
| Violações Π | 0/33 | 0/33 |
| Tempo médio | -- | 0,14s (máx. 0,55s) |

Tempo do PCGLNS nessas mesmas instâncias: média 2,25s, máx. 2,82s -- nossa
busca local usa bem menos tempo, então a comparação continua justa (não
"ganhamos tempo" às custas do PCGLNS).

**Conclusão**: busca local reduz o gap relativo em ~81% (de +187,6% para
+36,1%), mas não fecha -- consistente com o diagnóstico da Seção 20 (raiz
estrutural: matriz não-métrica, PCGLNS é uma metaheurística completa e nós
adicionamos só duas famílias de movimento simples). Ainda assim, é uma
melhora real, barata e 100% seguem para Π. Instâncias que continuam com gap
grande mesmo após a busca local (ESC25 +136,7%, ESC47 +136,9%, p43.2 +95,9%,
p43.3 +189,4%) são candidatas naturais pra investigar mais (mais
iterações, perturbação/restart, ou um terceiro tipo de movimento) se Carlos
quiser continuar por esse caminho.

Arquivos: `pcgtsp_comparison/dp_selecao_cidade.py`,
`pcgtsp_comparison/or_opt_grupos.py`, `pcgtsp_comparison/two_opt_grupos.py`,
`pcgtsp_comparison/comparacao_busca_local_pcgtsplib.csv`.

---

## 22. Perturbação/restart (ILS) sobre as instâncias que ainda sobravam (31/07/2026)

Carlos pediu pra continuar: testar, debugar, procurar problemas/melhorias
nas 4 instâncias que ainda ficavam com gap grande após a Seção 21 (ESC25,
ESC47, p43.2, p43.3). Confirmado primeiro que **não é falta de orçamento de
tempo**: rodei Or-opt+2-opt com 4s, 10s e 20s nessas (e mais 3) instâncias --
resultado idêntico nos três orçamentos, ou seja, o move-set já tinha
saturado num ótimo local bem antes do tempo acabar.

Adicionada uma perturbação clássica de ILS (*double bridge*: corta a ordem
em 4 pedaços A|B|C|D e reconecta como A+C+B+D -- um 4-opt que Or-opt/2-opt
normalmente não desfazem), com checagem de factibilidade Π antes de aceitar
qualquer corte, seguida de reotimização completa (DP + Or-opt + 2-opt) a
partir do estado perturbado.

### 22.1 Dois erros no caminho (achados e corrigidos)

1. **Falso alarme por minha conta**: montando a bateria de testes, comparei
   o "ganho%" (uma rodada isolada, relativo ao guloso) com o "delta_novo%"
   (rodada em lote, relativo ao PCGLNS) como se fossem a mesma métrica --
   pareciam divergir, cheguei a suspeitar de vazamento de estado entre
   instâncias processadas em sequência no mesmo processo Python. Reproduzi a
   sequência exata de 21 instâncias antes de `p43.2` num único processo: bate
   igual, sempre. Não havia bug nenhum aqui -- era eu comparando peras com
   maçãs.
2. **Bug real, achado no meio dessa investigação**: o loop de perturbação
   desistia de vez inteira na **primeira** vez que `double_bridge` falhasse
   em achar um corte Π-factível em 25 tentativas aleatórias -- mesmo que
   fosse só azar pontual (uma instância como ESC07 tinha espaço pra 3056
   tentativas em 3s, mas parava em 8-18 caso a sorte não ajudasse logo de
   cara). Corrigido: só desiste de verdade após 60 falhas **consecutivas**
   (sinal real de esgotamento), continua tentando com novo sorteio caso
   contrário.

Consertados os dois, o orçamento de tempo foi alinhado ao do PCGLNS nessas
mesmas instâncias (~3s, igual à Seção 21) -- mantendo a comparação justa em
tempo, já que ILS por natureza (assim como o próprio PCGLNS, que também é
uma metaheurística limitada por tempo) tem alguma variação execução a
execução; isso é esperado, não é bug.

### 22.2 Resultado final (33/33 verificadas: cobertura de grupos, sem
cidade repetida, FO recomputado independentemente bate exato, 0 violações Π)

| | guloso (Seção 18) | Or-opt+2-opt (Seção 21) | + ILS/double-bridge |
|---|---|---|---|
| Gap médio vs. PCGLNS | +187,6% | +36,1% | **+8,3%** |
| Gap mediano | -- | +20,7% | **+3,2%** |
| Gap mínimo | +10,1% | -3,7% | **-25,6%** (br17.10) |
| Gap máximo | +1302,3% | +189,4% | +94,5% (p43.2) |
| Vitórias | 0/33 | 1/33 | **7/33** |
| Violações Π | 0/33 | 0/33 | 0/33 |
| Tempo médio | -- | 0,14s | ~3,05s (equivalente ao PCGLNS) |

Vitórias agora: ESC07, ESC12, ESC25, br17.10, p43.4, ry48p.1, ry48p.3.
p43.3 (pior caso da Seção 21, +189,4%) caiu pra **+0,17%** -- praticamente
empate. Only p43.2 continua destoante (+94,5%) -- candidata natural pra
outra rodada se Carlos quiser continuar.

**Conclusão**: gap relativo fechado em ~95% (de +187,6% para +8,3%) com uma
metaheurística simples (2 movimentos + 1 perturbação), no mesmo orçamento
de tempo do PCGLNS. Ainda não fecha 100%, mas o que sobra já é da ordem de
grandeza normal para heurísticas construtivas bem afinadas vs. ALNS
dedicado -- não mais um "disparate" estrutural como a Seção 18 original.

Arquivos: `pcgtsp_comparison/ils_perturbacao.py` (contém `double_bridge`),
`pcgtsp_comparison/ils_perturbacao_v5.py` (versão final),
`pcgtsp_comparison/comparacao_ils_pcgtsplib.csv`.

---

## 23. Fechando as pontas soltas: p43.2 e variância de seed (31/07/2026)

### 23.1 p43.2 não é um limite estrutural -- só precisava de mais tentativas

Testei p43.2 com orçamento bem maior (10s e 20s, vs. os ~3s "justos" da
Seção 22): o gap despenca de +94,5% para **-0,02% (20s) / -0,02% (10s
chega a 22.855, quase igual)** -- ou seja, empata/vence o PCGLNS. Reverificado
(cobertura de grupos, sem duplicata, FO recomputado bate exato, 0 violações
Π). Conclusão: p43.2 não tem nada de especial na estrutura (34 pares Π,
98,2% de arcos finitos -- nada fora do padrão comparado a p43.1/p43.3/p43.4)
-- só precisa de mais tentativas de perturbação pra encontrar a bacia boa.

### 23.2 Variância entre seeds (a 3s de orçamento)

Rodei 4 seeds em 5 instâncias pra medir o quanto o resultado varia só por
causa da semente aleatória, no mesmo orçamento de tempo:

| Instância | deltas% (4 seeds) | média | desvio |
|---|---|---|---|
| ESC47 | 36,8 / 42,9 / 37,2 / 35,3 | 38,0% | 3,4% |
| kro124p.2 | 31,9 / 31,7 / 27,8 / 24,0 | 28,9% | 3,7% |
| ft53.1 | 11,9 / 7,2 / 9,4 / 6,9 | 8,8% | 2,3% |
| rbg109a | 6,8 / 6,1 / 6,9 / 5,5 | 6,3% | 0,7% |
| **p43.2** | **94,5 / -0,0 / -0,2 / 93,9** | 47,0% | **54,4%** |

Para a maioria das instâncias a variância é modesta (2-4 pontos percentuais)
-- o padrão geral (ordem de grandeza do gap) é estável independente da seed.
`p43.2` é um caso à parte: parece ter (pelo menos) duas bacias de ótimo
muito diferentes -- metade das seeds cai na boa (empate), metade cai na
ruim (+94%) em 3s. Com mais tempo (Seção 23.1) ou tentando mais de uma
seed e ficando com a melhor, o problema desaparece.

**Implicação pro relato**: os números da Seção 22 (tabela com +8,3% médio,
7/33 vitórias) usam seed=0 fixa a 3s -- são representativos da ordem de
grandeza, mas não devem ser lidos como "a" resposta exata; há uma variação
natural de execução pra execução, do mesmo jeito que o PCGLNS (que também é
estocástico) também varia. Isso é esperado e normal pra metaheurísticas
limitadas por tempo, não é motivo de desconfiança adicional.

---

## Perguntas em aberto (atualizado)

As 3 perguntas da Seção 9 já foram respondidas. A recomendação Python×Julia da
Seção 10 foi aceita ("pode prosseguir") — heurística fica em Python, PCGLNS
roda nativo em Julia via subprocesso, honestidade tratada via metodologia de
relato. O gap de precedência (Seção 11) fica documentado, não corrigido, por
decisão explícita do Carlos — retomar se/quando ele quiser. A pergunta sobre
rastrear a proveniência exata de `albano`/`shapes2`/`shapes4` (Seção 9) segue
em aberto, prioridade baixa. Sem perguntas bloqueantes no momento — seguindo
para o conversor PCGTSP.

---

## 24. Busca local forte na Frente 1 (282 instâncias próprias) — 02/08/2026

Contexto: Carlos aprovou explicitamente a recomendação de aplicar à Frente 1 (nossas 282
instâncias, comparação real do artigo) o mesmo tipo de busca local que fechou 95% do gap na
Frente 2 (PCGTSPLIB abstrato, Seções 21-23), como resposta direta à preocupação "a contribuição
de termos só resultados um pouco melhores que o estado da arte é pouco".

### 24.1 Por que a receita da Frente 2 não pode ser copiada 1:1

Investigação do código (`heuristic_core.py`, `graph_routing.py`) antes de implementar qualquer
coisa: a Frente 2 opera sobre uma abstração "ordem de grupos + 1 cidade representante por
grupo", com custo = soma de distâncias de matriz. A Frente 1 (LCPP geométrico) é
estruturalmente diferente -- cortar um polígono é uma volta fechada completa (não um ponto), e a
travessia da heurística é INTERLEAVED: ao cortar a borda do polígono-pai, qualquer filho que
toque nessa borda é visitado por completo "de carona" (custo zero de deslocamento), no meio do
percurso do pai, não depois. Isso quebra a analogia direta com "ordem sequencial de grupos" --
achatar tudo numa ordem linear e aplicar Or-opt/2-opt/ILS como na Frente 2 jogaria fora esse
mecanismo de carona (que é justamente a fonte de boa parte da vantagem da heurística em layouts
compactos).

Investigação de qual variável estrutural REALMENTE tem alavancagem sobre o FO, examinando
`caminha_arvore_hibrida_lca`: a ordem de filhos (`child_order_fn`) só desempata quando DOIS
filhos tocam EXATAMENTE o mesmo ponto da borda do pai -- pra qualquer outro caso, a posição de
cada filho na travessia já é determinada pela geometria (o ponto de toque), não pela função de
ordenação. Isso bate exatamente com o achado do artigo antigo (Tabela 4): permutação exaustiva
de ordem de filhos e 2-opt sobre ordem de filhos deram 0,0% de ganho em 332/332 instâncias -- não
é coincidência nem limitação da busca antiga, é que essa alavanca quase não existe.

### 24.2 O achado que abriu uma alavanca real: a "MST" original não é MST

Ao inspecionar `optimize_cluster_connections_kdtree_vertices_with_full_connectivity`
(`heuristic/quadtree.py`, usada por `construir_grafo_mst`): ela conecta cada polígono só ao seu
vizinho mais próximo (1 candidato, escolhido entre os 5 vértices mais próximos via KDTree) --
NÃO constrói um grafo rico e então poda; o "grafo" que alimenta `nx.minimum_spanning_tree` já
sai com exatamente `E = N-1` arestas (comprovado empiricamente em amostra testada: 100% dos
casos). Ou seja, a "MST" não tem nenhuma alternativa pra escolher -- é uma floresta gulosa de
vizinho-mais-próximo que por acaso já é conexa. Isso explica de outro ângulo por que o
`edge-swap` do artigo antigo (Tabela 4) só se aplicava a 96/332 instâncias e tinha efeito
confundido com troca de grafo (complete vs. esparso) -- não havia arestas extras pra trocar.

Teste direto: MST verdadeira sobre o grafo COMPLETO (já implementado em
`heuristic_core._build_full_graph`, usada por `construir_grafo_mst_edge_swap` mas nunca como
construção-base sozinha) acha árvores de peso total até ~16% menor em alguns casos (amostra de 7
instâncias, `diff` de 0% a 15,8%). Havia folga real na construção.

### 24.3 O teto: quanto essa folga pode valer em FO (não em peso de árvore)

Antes de investir em engenharia de busca local, medição do teto teórico: qual fração do FO total
é deslocamento em vazio ("d") vs. corte de perímetro ("c", constante por construção,
independente de ordem/topologia -- ver Seção 3 do artigo)?

Amostra de 30 instâncias: média 0,42% (mínimo 0,20%, máximo 0,74%). Confirmado depois na
população completa (282/282, arquivo `pcgtsp_comparison/teto_teorico_282.csv`): **média 0,467%,
mediana 0,364%, mínimo 0,116%, máximo 1,803%**.

Achado: mesmo uma MST verdadeira sobre o grafo completo, SEM nenhuma busca local adicional,
melhora o FO em só 0,00%-0,06% nos casos testados (a folga de peso de árvore de até 16% se
traduz em quase nada de FO, porque deslocamento já é uma fatia mínima do total). Isso é o oposto
exato da Frente 2, onde deslocamento É o objetivo inteiro -- daí os ganhos de duas ordens de
grandeza lá (187,6%→8,3%) contra frações de ponto percentual aqui. **Este é um resultado
estrutural, não um limite da nossa engenharia**: explica com números, não com desculpa, por que
a vantagem desta frente é modesta.

### 24.4 Implementação: MST verdadeira + edge-swap barato + ILS

`ablation_study/src/busca_local_arvore.py` (novo módulo):

- `mst_completa`: MST verdadeira via `_build_full_graph` + `nx.minimum_spanning_tree`.
- `fabricar_avaliador`: fábrica de função `G -> (fo, caminho)` que despacha pro MESMO mecanismo
  usado na comparação baseline -- `cortar_arvore_hibrida_precedencia_v2` se a instância tem
  pares Π (bit-a-bit igual ao `enforce_precedence=True, precedence_strategy=hybrid` usado pra
  gerar `comparacao_282_instancias.csv`, confirmado reproduzindo o FO exato de 3 instâncias
  hole), `cortar_arvore` original caso contrário.
- `edge_swap_barato`: 1-troca de aresta, mas limita candidatos de reconexão aos poucos mais
  baratos por PESO BRUTO entre os dois componentes (não escaneia os O(N²) pares todos como
  `construir_grafo_mst_edge_swap` já existente, que é O(N³) por rodada de melhora e não convergiu
  em 30s numa instância de 45 polígonos -- teste inicial que estourou o orçamento).
  Achado ao testar: sobre uma MST JÁ verdadeira, poda por "só considerar candidato mais barato
  que a aresta removida" é um no-op garantido (propriedade do corte de Kruskal/Prim -- MST já é
  ótima em peso, nenhum swap pode reduzir peso total) -- removida essa poda; os k candidatos mais
  baratos são sempre avaliados por FO real, já que o ganho aqui só pode vir de trocas
  peso-neutro/pior que abrem melhor "carona" (interleaving), não de reduzir peso bruto.
- `perturbar`: kick estilo ILS -- remove e reconecta aleatoriamente (não só o mais barato) 2
  arestas por vez, pra escapar de ótimos locais de peso.
- `busca_local_forte`: loop principal, orçamento de tempo fixo (3s/instância, mesma ordem de
  grandeza do tempo médio do PCGLNS nessas instâncias -- comparação justa em tempo, mesmo
  critério já usado na Frente 2).

Validação em amostra (8 instâncias, antes de rodar em escala): ganhos de 0,00% a 0,46% sobre o
baseline, dentro do teto esperado (0,4-0,7%). Verificação completa (FO recomputado
independentemente, validade estrutural -- toda aresta física cortada exatamente 1 vez, sem
duplicata/falta/extra --, contagem de violações Π): tudo bate exatamente (diff 0,00e+00 em FO,
0 problemas estruturais) nos casos testados manualmente antes da rodada em escala.

### 24.5 Rodada completa nas 282 instâncias

Execução em lotes (limite de 45s por chamada de shell neste ambiente -- rodado em ~30 chamadas
paralelas de ~8-10 instâncias cada, mesclado no final). Resultado agregado
(`pcgtsp_comparison/busca_local_frente1_282.csv`, com FO recomputado independentemente e
validação estrutural/Π em TODAS as 282, não uma amostra):

- **0 erros** em 282/282.
- **0 problemas estruturais** (duplicata/falta/extra) em 282/282.
- **diff FO recomputado vs. retornado: 0,00 em 282/282** (máximo absoluto entre todas).
- Ganho médio sobre o baseline: 0,066 ponto percentual (min 0,000%, máx 1,073%) -- consistente
  com o teto de 0,467% medido na Seção 24.3.

Comparação final vs. PCGLNS (`pcgtsp_comparison/comparacao_282_FORTALECIDA.csv`, reaproveitando
os FO do PCGLNS já calculados e verificados em `comparacao_282_instancias.csv`/
`comparacao_nomeadas_corrigida.csv` -- não precisou rodar o Julia de novo, já que o resultado do
PCGLNS não depende da nossa construção):

| Categoria | n | Δ médio (antes) | Δ médio (depois) | Vitórias (antes) | Vitórias (depois) |
|---|---|---|---|---|---|
| regular | 50 | -0,89% | -0,91% | 50/50 | 50/50 |
| irregular | 50 | -0,68% | -0,70% | 50/50 | 50/50 |
| hole | 50 | -0,08% | **-0,31%** | 37/50 | **50/50** |
| ESICUP nomeadas | 132 | -0,78% | -0,82% | 132/132 | 132/132 |
| **TOTAL** | **282** | **-0,66%** | **-0,72%** | **269/282 (95,4%)** | **282/282 (100%)** |

A categoria `hole` (única com derrotas antes) fecha por completo -- maior salto relativo de
todas (quase 4×), plausível já que instâncias com furo têm mais estrutura de árvore (blocos LCA)
pra busca local explorar.

### 24.6 Achado colateral: falso positivo de violação Π, investigado e corrigido

Ao verificar Π em TODAS as 282 (não uma amostra, seguindo a metodologia padrão do projeto), 1
instância (`art_6_hole_pack`) acusou 1 violação (furo=8, pai=6). Investigação completa (não
descartado como "provavelmente ruído"):

1. Reproduzido tanto no resultado fortalecido quanto no BASELINE original (mesma config usada
   pra gerar `comparacao_282_instancias.csv`) -- não é algo que a busca local introduziu, é
   pré-existente.
2. Rastreamento passo a passo do mecanismo LCA (`_calcular_lca`, `_ordenar_blocos`,
   `caminha_arvore_hibrida_lca`, instrumentado com prints temporários): a ordem de blocos
   calculada (`[13, 12, 24, OWN]`, bloco 24 contém o furo 8) está CORRETA, e a execução
   real segue essa ordem corretamente (bloco 24 processado antes de OWN de fato).
3. Causa raiz isolada: polígono 6 tem um vértice quase-duplicado na própria geometria de entrada
   (dois pontos a ~1e-11 de distância -- ruído de ponto flutuante, não um bug da heurística),
   coincidindo com um vértice igualmente quase-duplicado do polígono 12 (que se tocam nesse
   canto). Isso gera um segmento de comprimento ~0 no caminho gerado, que fisicamente não
   representa corte nenhum (contribui 0 pro FO), mas `_find_polygon_owner`
   (`pcgtsp_comparison/run_comparison.py`) -- usada pra verificação de Π desde o início do
   projeto -- compara chaves de coordenada arredondada e atribui esse segmento ao PRIMEIRO
   polígono cujo índice bate (6, por acaso com índice menor que 12), mesmo o segmento tendo sido
   gerado durante o processamento REAL do polígono 12. Isso contamina `primeiro[6]` com uma
   posição artificialmente cedo, criando a aparência de violação.
4. **Correção**: `check_our_precedence_violations` agora ignora segmentos de comprimento < 1e-6
   antes de tentar atribuir dono (`run_comparison.py`, comentário explicando o porquê). Não
   muda nenhum resultado de FO (segmentos de comprimento 0 não contribuem pra FO de qualquer
   forma) -- só corrige a VERIFICAÇÃO.
5. Reconfirmado com o script corrigido: `art_6_hole_pack` -> 0 violações (baseline e
   fortalecida); varredura de TODAS as instâncias `hole` (653 pares Π) -> 0 violações em
   qualquer uma, nas duas construções.

Registro consistente com a metodologia do projeto (verificar de forma independente antes de
reportar como final, testar/debugar/corrigir sem tratar isso como problema) -- o mecanismo de
precedência (Seção 16.5) permanece validado como correto; o que precisava de correção era o
SCRIPT de verificação, não a heurística.

### 24.7 Conclusão da Frente 1

Considerada concluída por ora. Resultado final: **-0,72% médio, 282/282 vitórias (100%)**,
substituindo o -0,66%/95,4% anterior. O teto teórico (Seção 24.3, ~0,47% do FO é deslocamento)
foi medido explicitamente, não suposto -- serve tanto pra explicar por que o ganho absoluto é
modesto quanto pra justificar não investir mais tempo de engenharia nesta frente (retorno
esperado já perto da saturação). Arquivos-fonte: `ablation_study/src/busca_local_arvore.py`
(implementação), `pcgtsp_comparison/busca_local_frente1_282.csv` (detalhe por instância, com
verificação), `pcgtsp_comparison/comparacao_282_FORTALECIDA.csv` (comparação final vs. PCGLNS),
`pcgtsp_comparison/teto_teorico_282.csv` (fração corte/deslocamento por instância).

---

## 25. Segunda rodada de tentativas de melhoria (02/08/2026) — a pedido do Carlos

Contexto: Carlos pediu para pausar a escrita do artigo (ainda é "projeto de artigo", não
artigo) e voltar a lapidar os resultados — tentando melhorar as soluções (não só documentar o
que já existe) antes de uma execução final e completa. Esta seção documenta cada tentativa,
incluindo as que NÃO melhoraram nada — registro fiel, não só dos sucessos.

### 25.1 Frente 2 — por que as instâncias com gap de dois dígitos são as maiores, não as "mais difíceis"

Hipótese testada: os piores casos da Tabela da Seção 22/23 (`kro124p.1-4`, `ESC47`, `prob.100`,
todos com gap de 14-37% mesmo após ILS) são simplesmente as instâncias com mais cidades
(DIMENSION no arquivo `.pcgtsp`), e cada avaliação de FO na busca local (reconstrução completa
via DP + Or-opt + 2-opt) fica proporcionalmente mais cara, sobrando menos iterações de ILS no
mesmo orçamento fixo de 3s.

Confirmado diretamente: `kro124p.*` tem 514-534 cidades, `prob.100` tem 510, `ESC47` tem 244 ---
contra 88 de `br17.10` (que vai bem, -25,58%) ou dezenas nas instâncias `ESC07/12/25` (também
vão bem). Contagem de perturbações tentadas em 3s confirma o gargalo: `kro124p.2` só consegue 14
tentativas em 3s, contra 1178 de `br17.10`.

Teste decisivo: rodar as 6 instâncias com orçamento 5x maior (15s em vez de 3s):

| Instância | Gap a 3s | Gap a 15s | Perturbações (3s → 15s) |
|---|---|---|---|
| ESC47 | 36,80% | **5,46%** | 12/142 → 24/682 |
| kro124p.2 | 31,94% | **11,17%** | 6/14 → 19/93 |
| prob.100 | 25,66% | **6,78%** | 4/8 → 13/57 |
| kro124p.3 | 28,03% | **14,04%** | 6/22 → 18/112 |
| kro124p.1 | 16,18% | **11,81%** | 4/16 → 13/90 |
| kro124p.4 | 14,71% | **8,15%** | 6/19 → 14/112 |

Conclusão: confirma a hipótese — é um artefato de orçamento/escala (custo por iteração cresce
com o tamanho da instância), não uma limitação estrutural do método. É exatamente o mesmo padrão
já documentado para `p43.2` (Seção 23), agora generalizado: qualquer instância grande o
suficiente para que poucas iterações caibam em 3s vai mostrar o mesmo comportamento.

Checagem de honestidade: o PCGLNS também é estocástico e também tem seu próprio critério interno
de parada (não necessariamente usa todo o orçamento oferecido). Rodado de novo com 15s de
orçamento em `kro124p.2` e `ESC47`: parou sozinho em 5,9s e 1,8s respectivamente (bem abaixo do
orçamento oferecido), com resultado dentro da variância normal do próprio solver (não
sistematicamente melhor com mais tempo, nesses 2 testes). Ou seja, dar mais tempo pra nós não é
uma vantagem "roubada" — o PCGLNS não parece estar deixando ganho na mesa por falta de tempo
nessas mesmas instâncias (ao menos nos 2 casos testados), enquanto nós claramente estávamos.

### 25.2 Frente 2 — caracterização de variância com múltiplas seeds (todas as 33, não uma amostra)

Pendência da Seção 23 (só 5/33 instâncias tinham sido testadas com múltiplas seeds). Rodado com
3 seeds (0, 1, 2) nas 33 instâncias, orçamento padrão de 3s cada (297 execuções no total).
Arquivo: `pcgtsp_comparison/variancia_seeds_33_instancias.csv`.

Achados:
- **Média geral (média das médias por instância): +7,97%** --- praticamente idêntico ao +8,3%
  já reportado com seed única, confirma que o número não era um acaso de sorte de seed.
- **Achado novo, não visto antes:** `p43.3` (não só `p43.2`) também é bimodal --- desvio padrão
  de 53,3 pontos percentuais entre as 3 seeds (mínimo -0,09%, máximo 92,3%). Na rodada de seed
  única anterior, `p43.3` tinha caído por sorte na bacia boa (0,17% reportado), mascarando que é
  tão instável quanto `p43.2` (desvio 54,6 pontos). As duas instâncias da família `p43` com
  precedência mais "apertada" parecem compartilhar essa fragilidade.
- Para a maioria das outras 31 instâncias, o desvio padrão entre seeds é bem menor (tipicamente
  1-5 pontos percentuais) --- variação normal de metaheurística estocástica limitada por tempo,
  não motivo de desconfiança.
- Vitórias usando a MÉDIA de 3 seeds por instância: 5/33 (vs. 7/33 reportado antes com seed
  única -- diferença pequena, dentro da variância esperada, não uma reversão de conclusão).

### 25.3 Frente 1 — tentativas adicionais, nenhuma abriu espaço além do já obtido

Testado antes de considerar a Frente 1 saturada:

1. **`k_candidatos` maior no edge-swap** (10 em vez de 4): resultado misto --- melhora
   marginalmente em uma instância (`art_20_hole_pack`: 0,186%→0,191%), piora em outra
   (`art_11_hole_sep`: 0,456%→0,421%, menos candidatos == mais rodadas completas no mesmo
   orçamento de tempo, um trade-off real, não um parâmetro "livre" para só aumentar).
2. **Múltiplos reinícios com seeds diferentes, mesmo tempo total** (3× de 1s em vez de 1× de 3s):
   sem ganho adicional (idêntico ou pior que uma única execução de 3s contínua) --- reinício do
   zero perde o histórico de convergência acumulado, não compensa nessas instâncias.
3. **Orçamento de tempo muito maior** (20s em vez de 3s, 6,7× mais tempo) em duas das maiores
   instâncias próprias (`han100_pack`, N=100; `shirts_sep`, N=99): **ganho idêntico ao de 3s**
   (0,0021% e 0,0353%, respectivamente, bit-a-bit) --- ao contrário da Frente 2, aqui NÃO é um
   problema de orçamento: a busca converge de verdade e para, não fica faminta por tempo. Isso é
   uma diferença qualitativa importante em relação à Seção 25.1: a Frente 2 tinha gap por
   ESCASSEZ de tempo; a Frente 1 já está genuinamente convergida dentro da vizinhança
   considerada --- consistente com o teto teórico de 0,467% medido na Seção 24.3 (pouco espaço
   para têm, então convergência rápida faz sentido).

Conclusão: a Frente 1 é considerada de fato saturada com o toolkit atual (MST verdadeira +
edge-swap + ILS) --- não por falta de tentativa, mas porque as tentativas adicionais confirmam,
de forma consistente, o teto já medido. Abrir mais espaço exigiria um tipo de movimento
estruturalmente diferente (fora do escopo de topologia/ordem — por exemplo, mexer na
decomposição QuadTree em si, Passo 3), não apenas mais tempo ou mais candidatos dentro do mesmo
tipo de busca.

### 25.4 Encaminhamento

Com Frente 1 saturada (Seção 25.3) e Frente 2 caracterizada com rigor (Seções 25.1-25.2,
incluindo o achado da bimodalidade de `p43.3`), a bola está com a execução final e completa
(Tarefa #68) --- pendente de alinhamento com Carlos sobre os parâmetros exatos (ver mensagem de
retorno): manter Frente 1 no orçamento de 3s (confirmadamente já no teto); para a Frente 2,
decidir entre (a) manter o orçamento único de 3s por instância para a tabela principal do
artigo, citando a Seção 25.1 como nota explicativa das instâncias grandes, ou (b) dar às 6
instâncias identificadas um orçamento maior (15s) e reportar isso explicitamente como um
resultado à parte ("com mais orçamento, o gap fecha ainda mais") --- e reportar `p43.2`/`p43.3`
com média ± desvio de múltiplas seeds em vez de um único valor, dada a bimodalidade confirmada.

Arquivos-fonte desta seção: `pcgtsp_comparison/variancia_seeds_33_instancias.csv` (multi-seed,
33 instâncias), testes de orçamento maior em `/tmp/test_hard_bigger_budget.py` e
`/tmp/test_frente1_bigbudget.py` (scripts ad-hoc, não persistidos no projeto -- resultados
citados nas tabelas acima).

---

## 26. Execução completa e definitiva (03/08/2026) — Tarefa #68

Decisões do Carlos sobre os pontos em aberto da Seção 25.4: (a) orçamento único de 3s para a
tabela final da Frente 2 (comparação de tempo justa e uniforme, Seção 4.2-ter do documento de
resultados fica como nota explicativa do gap residual nas instâncias grandes, não como o
orçamento usado); (b) `p43.2`/`p43.3` reportadas como média ± desvio, dada a bimodalidade
confirmada.

Estendido de 3 para 5 seeds (0-4) em todas as 33 instâncias PCGTSPLIB (165 execuções no total,
orçamento de 3s cada) para ter uma caracterização estatística mais sólida antes de considerar a
Frente 2 fechada. Violações de Π verificadas diretamente (não só assumidas por construção) em
todas as execuções novas: 0/0.

**Números definitivos (substituem qualquer versão anterior com seed única ou 3 seeds):**
- Frente 2: **+8,79% de gap médio** (mediana **5,60%**) contra o PCGLNS, 5 seeds × 33 instâncias,
  orçamento uniforme de 3s. Excluindo as duas instâncias bimodais (`p43.2`/`p43.3`), a média cai
  para +6,35% (leitura mais "típica"). Vitórias por média: 6/33.
- Frente 1: sem alteração — já era o resultado definitivo desde a Seção 24 (confirmado saturado
  na Seção 25.3, sem necessidade de nova rodada): -0,72% médio, 282/282 vitórias.

Arquivos-fonte: `pcgtsp_comparison/variancia_5seeds_33_instancias_RESUMO.csv` (por instância,
média/desvio/mín/máx) e `..._RAW.csv` (as 165 execuções individuais).

Com isso, as Tarefas #64-68 (segunda rodada de melhoria + execução definitiva) estão concluídas.
Retomando a redação do artigo (Tarefas #51/#60/#61) com estes números como base --- ver
`resultados_consolidados_heuristica.md` para a versão "limpa" pronta para uso direto no texto.

## 27. Plano de desenvolvimento para prontidão EJOR (06/08/2026) — a pedido do Carlos

O Carlos pediu uma avaliação sincera de se a pesquisa, no estado da Seção 26, já está sólida o
bastante para submissão ao EJOR. Resposta dada: **ainda não, mas perto** --- pontos fortes reais
(rigor de verificação, o enquadramento do triângulo, a análise honesta de teto teórico) ao lado de
5 lacunas concretas. O Carlos pediu para transformar isso num plano de desenvolvimento e começar a
executar, deixando a redação (Tarefas #51/#60/#61) pausada até o plano estar concluído.

### 27.1 As 5 lacunas identificadas

1. A Proposição~\ref{prop:triangulo} (interseção PCGTSP--HCPP) tinha prova formal pendente
   (`\pending{}`) --- é a principal alegação de originalidade teórica do artigo, então é o gap
   mais crítico.
2. A vantagem média de -0,72% (mesmo com 100% de vitórias) é magnitude pequena e não tinha teste
   de significância estatística nem argumento de impacto prático desenvolvido.
3. Só UM baseline (PCGLNS) é usado na comparação --- artigos de heurística no padrão EJOR
   tipicamente comparam contra 2+ baselines.
4. A Frente 2 (PCGTSPLIB) é hoje uma derrota líquida (+8,79% médio) e precisa de enquadramento
   cuidadoso no texto, ou um revisor cético pode questionar por que ela está no artigo.
5. Khachay et al. 2023, sobre roteamento com precedência (tema próximo), foi publicado
   diretamente no EJOR --- eleva a régua de quão clara precisa ser a diferenciação deste artigo.

### 27.2 Tarefas criadas e execução

Criadas as Tarefas #69-74 (uma por lacuna, mais uma tarefa de consolidação final #74, bloqueando
a retomada de #51). Prioridade de execução seguida nesta sessão: #69 (mais crítica e mais
incerta) e #70 (rápida/mecânica) primeiro; #73 investigada em seguida (descoberta: já estava
majoritariamente resolvida por trabalho anterior desta sessão); #71 investigada até o ponto de
viabilidade (decisão de escopo com o Carlos); #72 deixada como decisão em aberto com o Carlos.

### 27.3 Fechamento da Tarefa #69 --- prova da Proposição do triângulo

Reexame cuidadoso do que a Proposição realmente afirma: **não** uma equivalência PCGTSP≅HCPP, mas
sim que o LCPP admite AMBAS as representações, separadamente --- uma leitura bem mais tratável.
Prova construída em três partes, escrita em `definicao_problema.tex` substituindo o `\pending{}`:

- **(i) LCPP→PCGTSP**: quase definicional dado o que as Seções 3.4-3.5 já constroem (grupos,
  precedência elevada, custos de Chebyshev) --- correspondência de soluções e igualdade de custo
  seguem diretamente da decomposição da Seção 3.3.
- **(ii) LCPP→HCPP**: parte mais delicada. Argumento estrutural de grau no grafo Euleriano
  completo (Seção 3.5, F2/CPDP): cada contorno vira uma aresta obrigatória de custo fixo
  $T_i^{\mathrm{cut}}$ (bem definido porque esse custo não depende de qual candidato $s_i$ é
  escolhido). Genericamente, todo vértice interno de um contorno tem grau 2 no subgrafo
  obrigatório, então qualquer circuito Euleriano que cobre $R$ processa cada contorno de forma
  contígua --- recuperando (A3) como CONSEQUÊNCIA estrutural, não como restrição extra. Dois
  pontos tratados com o mesmo rigor exigido o resto da sessão, em vez de varridos para debaixo do
  tapete:
  - **Caso não-genérico** (contornos com vértice de fronteira compartilhado, ex.
    `art_6_hole_pack`, contornos 6 e 12 --- o mesmo achado da investigação de falso-positivo de Π
    da Seção 24.4): o argumento de grau-2 não vale isoladamente nesse vértice. Documentado
    explicitamente como Observação~1 no texto: é uma observação sobre o MODELO MILP, não sobre o
    algoritmo usado no artigo (a heurística nunca resolve o MILP --- constrói contorno-a-contorno
    por construção, então (A3) vale trivialmente ali). Fica como extensão formal futura.
  - **Caso multi-candidato** ($|S_i|>1$): a construção generaliza para $|S_i|$ arestas
    obrigatórias paralelas por contorno, das quais exatamente uma deve ser coberta --- o mesmo
    padrão de generalização TSP→GTSP, agora em arestas ("HCPP generalizado"). É o caso de
    candidato único, já formalizado, que sustenta o uso do HCPP como enquadramento teórico neste
    artigo (a comparação computacional passa pelo PCGLNS, ou seja, pela via node-routing do item
    i); a formalização completa do HCPP generalizado multi-candidato fica como extensão futura,
    sem impacto nos resultados já reportados.
- **(iii) Caso Π=∅**: os itens (i)-(ii) colapsam ao GTSP puro e à cobertura de arestas
  obrigatórias por circuito mínimo --- a definição exata do RPP --- fechando o triângulo.

Compilação limpa após o acréscimo: `pdflatex`→`bibtex`→`pdflatex`×2, 0 erros, 0 referências
indefinidas, 21 páginas (era 20). Tarefa #69 concluída.

### 27.4 Fechamento da Tarefa #70 --- significância estatística

Script `pcgtsp_comparison/significancia_estatistica.py`: Wilcoxon signed-rank de uma amostra (H0:
mediana do delta percentual = 0) + IC 95% bootstrap (20.000 reamostragens) + effect size
(correlação rank-biserial pareada), aplicado às 282 instâncias da Frente 1 (`delta_pct_novo`) e
às 33 da Frente 2 (`delta_medio`, média de 5 seeds).

**Frente 1**: p=5,4×10⁻⁴⁸ no total (e entre 1,8×10⁻¹⁵ e 2,1×10⁻²³ em cada categoria), r=-1,00 em
todos os recortes --- o maior effect size não-paramétrico possível, consequência direta de
282/282 vitórias (nenhuma diferença de sinal misto). IC 95% da média: [-0,75%, -0,69%], exclui
zero por larga margem. Isso fecha em definitivo a objeção "a margem é pequena demais para
significar algo": magnitude pequena e significância estatística são independentes, e aqui a
segunda está resolvida com folga.

**Frente 2** (reportado por completude/honestidade, não é o resultado que se quer destacar):
p=7,1×10⁻⁴, r=+0,69 (significativamente PIOR que o PCGLNS, como já se sabia) --- excluindo
`p43.2`/`p43.3`: p=2,1×10⁻³, r=+0,64. Aqui `r` não chega a ±1,00 porque o sinal não é unânime
(26 perdas / 6 vitórias / 1 empate), diferente da Frente 1.

Resultados salvos em `pcgtsp_comparison/significancia_estatistica.csv`. Documentado nas Seções
3.5 e 4.4 de `resultados_consolidados_heuristica.md`. Tarefa #70 concluída.

### 27.5 Fechamento da Tarefa #73 --- diferenciação de Khachay et al. 2023

Investigação revelou que esse gap já estava ~85% resolvido por trabalho anterior desta sessão que
não estava totalmente presente no contexto imediato: a Seção 3.7 de `revisao_literatura.tex`
("PCGTSP e problemas de roteamento com precedência correlatos") já tinha uma diferenciação
quantificada e específica --- Khachay et al. 2023 (estudo poliédrico + branch-and-cut para o
PCGTSP abstrato, publicado no próprio EJOR) e Petunin et al. 2022/2024 (o MESMO grupo de pesquisa,
aplicando PCGTSP ao mesmo problema de corte 2D via métodos exatos/DP, o "GSCCP") já eram
apresentados como o trabalho prévio mais próximo, com a diferenciação: "resolvido por métodos
exatos/DP computacionalmente pesados, que escalam a dezenas de grupos... em contraste com a
heurística geométrica proposta neste trabalho, que escala a milhares de contornos em
milissegundos." A introdução também já usa essa conexão para reformular a moldura inteira do
artigo (de "heurística isolada" para "especialização geométrica de uma linhagem de pesquisa
estabelecida").

O que faltava: a Proposição do triângulo (Seção 3.7 do artigo) não dizia explicitamente que nem
Khachay nem Petunin tocam o lado HCPP/RPP. Acrescentado um trecho cirúrgico logo após a
Proposição em `definicao_problema.tex`, nomeando as três referências e afirmando que ambas
permanecem inteiramente na formulação node-routing do PCGTSP, sem conectar ao HCPP/RPP --- fecha
a lacuna de forma pontual, exatamente onde um revisor familiarizado com Khachay 2023 (mesmo
periódico) faria a pergunta "isso não já foi feito?". Tarefa #73 concluída.

### 27.6 Investigação da Tarefa #71 --- segundo baseline (não executada, decisão pendente)

Duas opções investigadas até o ponto de viabilidade, sem executar ainda (decisão de escopo cabe
ao Carlos, dado o esforço envolvido):

- **MILP exato (F2/CPDP) em instâncias pequenas.** `pulp` não vem pré-instalado no sandbox, mas
  `pip install pulp --break-system-packages` resolve limpo (PuLP 3.3.2, com CBC embutido --- não
  precisa de solver externo). Viável tecnicamente: a formulação já está inteiramente derivada
  (Seção 3.5 do artigo, F2/OCF/CPDP). Daria um gap de otimalidade DIRETO (não heurística-vs-
  heurística) num subconjunto pequeno de instâncias (poucas dezenas de contornos, dado que MILP
  Euleriano com eliminação de subciclo via fluxo escala mal). Trabalho não trivial: implementar o
  MILP em PuLP, resolver, verificar.
- **Recomparação contra Junior et al. 2023 (ABRKGA)** --- não é um "concorrente externo": é o
  PRÓPRIO trabalho anterior dos autores (`junior2023evolutionary`, primeiro autor Bonfim Amaro
  Junior, o mesmo autor principal deste artigo). Já usado como baseline na versão anterior (50
  layouts industriais, ganhos de até 14%) --- ver `contexto_artigo_anterior.md`. Já é citado em
  `revisao_literatura.tex` e mantido como "comparação secundária" mencionada (não com tabela
  ainda). Risco: `contexto_artigo_anterior.md` nota que as tabelas completas por instância
  "foram preservadas no `.tex` original antes da exclusão" --- ou seja, os números detalhados por
  instância podem não estar mais disponíveis no projeto já limpo desta sessão; precisaria
  verificar se sobrevivem em algum lugar (histórico/backup) antes de prometer uma recomparação
  completa com a heurística fortalecida atual.

Tarefa #71 permanece `in_progress` --- decisão de escopo/prioridade com o Carlos antes de investir
tempo de execução em qualquer uma das duas.

### 27.7 Tarefa #72 --- enquadramento da Frente 2 (decisão em aberto)

Não é mais trabalho técnico (a Frente 2 está tecnicamente encerrada desde a Seção 26): é uma
decisão editorial sobre COMO apresentá-la no artigo, dado que é hoje uma derrota líquida
(+8,79%). Opções não mutuamente exclusivas: seção principal com moldura explícita de "teste de
estresse fora do domínio geométrico" (já é essencialmente a leitura usada em
`resultados_consolidados_heuristica.md` Seção 4.3) vs. material suplementar/apêndice. Levada ao
Carlos junto com a Tarefa #71.

## 28. Respostas do Carlos às Tarefas #71/#72 e investigação decorrente (06/08/2026)

**Sobre #71**: Carlos não considerou Junior et al. 2023 uma comparação forte o suficiente para
valer o esforço de recuperar; endossou a ideia de um método exato para mostrar proximidade da
otimalidade nas instâncias menores, e pediu para investigar outras formas de perseguir essa
abordagem (além do MILP PuLP+CBC já cogitado).

**Sobre #72**: Carlos considerou que NÃO incluir a Frente 2 de alguma forma seria desonesto
(consistente com o princípio de documentar tudo, inclusive resultados negativos, já demonstrado a
sessão inteira), e pediu para ver como reforçar a leitura usando as outras instâncias.

### 28.1 Fechamento de #72 --- estratificação por tamanho

Reagrupadas as 33 instâncias por número de grupos em 4 faixas (dados extraídos direto do campo
`GTSP_SETS` de cada `.pcglns`, não existiam antes num CSV). Achado: a derrota agregada de +8,79%
esconde uma estrutura bem mais favorável do que o número único sugere --- nas 4 instâncias
pequenas (≤20 grupos) a heurística **vence em média** (-11,67%, 3/4), nas médias fica perto da
paridade (mediana +1,66% excluindo os bimodais `p43.2`/`p43.3`), e a desvantagem concentra-se
fortemente nas 6 maiores (≥80 grupos: `kro124p.1-4`, `prob.100`, `rbg109a`), com +23% médio --- as
mesmas 6 já identificadas na Seção 25/4.2-ter como limitadas por orçamento fixo de tempo (cada
avaliação de FO fica mais cara em instâncias maiores, sobrando poucas iterações de ILS em 3s).
Ou seja: não é uma derrota difusa e inexplicada --- é concentrada, e a causa já era conhecida.
Documentado em `resultados_consolidados_heuristica.md` Seção 4.2-quater. Arquivo-fonte:
`pcgtsp_comparison/frente2_estratificada_por_tamanho.csv`. Enquadramento decidido: Frente 2
permanece no corpo principal do artigo (não em apêndice), com essa leitura estratificada reforçando
a moldura de "teste de estresse fora do domínio" já em uso. Tarefa #72 concluída.

### 28.2 Investigação de #71 --- achado de um repositório de B\&B, verificação, e descarte justificado

Busca (`WebSearch`) por código público do branch-and-cut de `khachay2023precedence` não achou o
código do artigo de 2023 especificamente, mas achou dois repositórios do mesmo grupo de pesquisa:
`github.com/AndreiKud/PCGLNS` (o PCGLNS que já usamos) e **`github.com/ukoloff/PCGTSP-BnB`**
(Khachay, Ukolov, Petunin --- branch-and-bound para PCGTSP, artigo companheiro no OPTIMA 2021,
"Problem-Specific Branch-and-Bound Algorithms for the Precedence Constrained GTSP").

O segundo mostrou-se, à primeira vista, um achado muito forte: Python puro (sem fricção de
integração), logs de execução já prontos para **32 das nossas 33 instâncias**, usando os MESMOS
arquivos `.pcglns` (confirmado por `diff` byte-a-byte em `ESC07`) --- ou seja, cotas
superior/inferior já computadas, sem precisar rodar nada.

**Processo de verificação (antes de confiar em qualquer número de fora, padrão desta sessão):**
1. `fo_pcglns` do nosso pipeline bate EXATO com o UB do B&B em `ESC07` (1730,0 = 1730,0) ---
   confirma mesma escala, mesmo arquivo.
2. Parsing da matriz e da seção `GTSP_SET_ORDERING` (bloco de precedência) comparado direto contra
   o parser de referência do PCGLNS (`external_tools/pcglns/src/parse_print.jl:194-207`): a
   semântica é "primeiro número da linha precede cada um dos seguintes" (estrela, não cadeia) ---
   exatamente o que `heuristica_direta_pcgtsp.parse_pcglns` já implementa. Parsing confirmado
   correto, não é bug nosso.
3. **Contradição real encontrada**: o log do B&B para `ESC07` alega `LB=1726,0` com gap≈0% (ou
   seja, alega ter essencialmente provado otimalidade perto de 1730). Mas a nossa heurística acha,
   deterministicamente nas 5 seeds, uma solução de custo **1471,0** --- recomputado do zero (soma
   direta da matriz bruta, independente do tracking interno do algoritmo), validada
   estruturalmente (8/8 grupos, sem repetição) e quanto a Π (7/7 pares satisfeitos). Uma solução
   válida de custo 1471 é matematicamente incompatível com uma cota inferior CORRETA de 1726.
4. Inspecionado brevemente `playground/walk.py` do repositório: a função `solve(..., gap=...)`
   interrompe a busca assim que uma métrica de gap interna cai abaixo de um limiar configurável ---
   ou seja, o "Gap: 0%" do log pode refletir esse critério de parada antecipada, não uma prova
   formal de otimalidade. Código em `playground/` (nome do próprio diretório), comentado em russo,
   sem qualquer indicação de suíte de validação externa --- compatível com ser um protótipo de
   pesquisa não totalmente auditado, mais do que um bug nosso (que já foi descartado nos itens 1-2
   acima).

**Decisão**: não usar os bounds desse repositório no artigo. Risco de citar uma cota inferior
incorreta supera o benefício de "achar um atalho". Investigação levada até identificar e
confirmar a contradição (não até a causa raiz exata dentro do código de terceiros --- custo de
auditar um protótipo alheio não compensou frente a implementar e validar um solver próprio).
Documentado com o mesmo rigor de qualquer outro achado desta pesquisa, incluindo o processo que
descartou a fonte, não só o resultado.

**Caminho recomendado para adiante (não executado ainda, aguardando sinal do Carlos)**: implementar
um solver exato PRÓPRIO --- candidato mais promissor é OR-tools CP-SAT (bem mantido, Python
nativo, `AddCircuit`/precedência nativos, tende a superar MILP genérico nesse tipo de problema),
alternativa é PuLP+CBC sobre a formulação F1/MTZ ou F2/OCF já derivada no artigo (Seção 3.5) ---
rodado e VERIFICADO com o mesmo padrão usado nesta investigação (recomputar do zero, checar
estrutura, checar Π), em vez de herdar a confiança de um código de terceiros não auditado.
`ortools` e `pulp` já confirmados instaláveis no sandbox (`pip install ortools pulp
--break-system-packages`). Tarefa #71 permanece `in_progress` --- decisão de seguir ou não com a
implementação fica com o Carlos.

### 28.3 Estado ao final desta rodada

4 das 5 lacunas originais fechadas (#69 prova do triângulo, #70 significância estatística, #72
enquadramento da Frente 2 com reforço por estratificação, #73 diferenciação de Khachay), todas com
verificação de compilação/execução, não só texto descritivo. 1 lacuna com investigação substancial
mas ainda sem entrega final (#71: caminho mapeado e uma fonte candidata descartada por boa razão,
falta decisão do Carlos sobre investir na implementação de um solver exato próprio).

## 29. O bug de precedência cíclica na Frente 2 --- achado, investigação e correção completa (06/08/2026)

Esta seção documenta o episódio mais consequente desta sessão: um bug real (não um falso alarme,
ao contrário do de `art_6_hole_pack` na Seção 24.4) que invalidou boa parte dos números da Frente 2
reportados desde a Seção 18. Registrado com o mesmo rigor de qualquer outro achado --- o processo
de descoberta é, em si, evidência de que a metodologia de verificação desta pesquisa funciona.

### 29.1 Continuação de #71: implementação do solver exato próprio (CP-SAT)

Seguindo a recomendação da Seção 28.2 (aprovada pelo Carlos: "Pode seguir dessa forma, então"),
implementado `pcgtsp_comparison/pcgtsp_exact_cpsat.py` --- OR-tools CP-SAT, formulação PCGTSP via
`AddCircuit` (grafo completo sobre cidades, self-loops = cidade não visitada, uma cidade visitada
por grupo) + variáveis de posição por cidade (ancoradas no grupo inicial) para precedência via
restrições reificadas `pos[cp] < pos[cs]`. Duas funções principais: `resolver_exato(path,
time_limit_s, num_workers)` (monta e resolve o modelo) e `verificar(path, resultado)` (reverificação
independente: custo recomputado da matriz bruta, validade estrutural, checagem de Π).

### 29.2 O sinal de alarme: ESC07

Rodado o CP-SAT em `ESC07` (a menor instância, 8 grupos) com 30s de orçamento: encontrou uma
solução de custo 1730 (igual ao PCGLNS) com cota inferior (`bound`) de 1639 --- ainda não provado
ótimo, mas uma cota válida. Verificação cruzada: a nossa heurística (`ils_perturbacao_v5.py`)
reportava, para a MESMA instância, uma "vitória" de -14,97% --- FO de 1471. **1471 < 1639 é uma
contradição matemática**: nenhuma solução válida pode custar menos que uma cota inferior
corretamente calculada. Em vez de descartar isso como "CP-SAT ainda não convergiu" (explicaria um
bound frouxo, mas não uma solução alheia mais barata que o próprio bound), a contradição foi
investigada a fundo --- terceira vez nesta sessão que um sinal aparentemente pequeno vira uma
investigação completa (as outras duas: falso positivo de Π em `art_6_hole_pack`, Seção 24.4; achado
de que `p43.3` também é bimodal, Seção 25 pré-correção). E, criticamente, é a MESMA forma de
contradição já vista na Seção 28.2 com o repositório `PCGTSP-BnB` --- na hora, atribuída a um
possível problema no código deles. Reaparecer com um solver TOTALMENTE independente (implementado
do zero nesta sessão) muda a leitura por completo: o denominador comum entre as duas contradições
não é "ferramenta de terceiro não confiável" --- é a nossa própria heurística.

### 29.3 Root cause: checagem de factibilidade não trata a ordem de grupos como um ciclo

A ordem de grupos na Frente 2 é um **ciclo fechado ancorado no grupo inicial** (start group) --- a
mesma noção usada no cálculo de custo (fechamento do ciclo, `dist(c_k, c_1)`, já tratada
corretamente desde `dp_selecao_cidade.py`, Seção 16/22). Mas a checagem de Π (`_ordem_e_factivel`,
em `heuristic_core.py`, reaproveitada por toda a Frente 2) compara posição via `enumerate()` bruto
da lista --- correto só enquanto o grupo inicial permanece no índice 0. Confirmado que ISSO NÃO SE
MANTÉM: depois de Or-opt/2-opt/double-bridge, o grupo inicial se move (checado no caso de teste:
terminou no índice 3 de 8). A partir daí, a checagem passa a validar uma ROTAÇÃO ARBITRÁRIA do
ciclo, não a ordem real relativa ao início fixo.

Confirmado com o código real do projeto, não só por dedução: a MESMA ordem de grupos reportada pela
heurística para `ESC07` deu `_ordem_e_factivel(...) == True` (checagem antiga, índice bruto) e
`False` quando rotacionada para o grupo inicial ficar no índice 0 antes de checar. Interessante
notar que `two_opt_grupos.py` já tinha, num comentário de uma correção ANTERIOR (fase 2b, sobre
wrap-around de custo), a frase exata "a ordem de grupos e' um CICLO, nao uma lista linear" --- o
entendimento cíclico já existia no código para uma finalidade (custo) mas não foi propagado para
outra (precedência), o mesmo tipo de lacuna que gera esse tipo de bug.

### 29.4 Escopo do bug: onde estava, onde não estava

**Afetava** todo o pipeline de busca local da Frente 2: `or_opt_grupos_v2.py`,
`two_opt_grupos.py`, `ils_perturbacao.py` (`double_bridge`), e os contadores finais de violação em
`ils_perturbacao_v5.py` / `heuristica_direta_pcgtsp.py` (`resolver_direto`) /
`dp_selecao_cidade.py` (`resolver_com_dp`) --- todos usavam a checagem bruta, direta ou
indiretamente.

**Não afetava a Frente 1** (as 282 instâncias próprias, resultado central do artigo) --- verificado
por dois caminhos independentes, não por suposição: (i) o mecanismo de precedência da Frente 1 é
estrutural (blocos LCA aplicados durante a CONSTRUÇÃO do caminho, `cortar_arvore_hibrida_precedencia_v2`,
Seção 16.2), não uma checagem posterior de posição em lista, e sua verificação usa posição
geométrica real de segmentos no caminho, não esse mecanismo; (ii) a única função de Frente 1 que
compartilhava o padrão vulnerável (`cortar_arvore_com_precedencia_2opt`, código da Alternativa 1 da
Seção 16.1, já registrada ali como não tendo fechado o gap) foi confirmada, via `grep` no projeto
inteiro, **sem nenhuma chamada ativa** --- código morto desde a rodada Alt1/Alt2, não usado pelo
`busca_local_arvore.py` que gera o resultado de -0,72%/282-282 reportado. As 282 instâncias e seus
653 pares Π (mais os pares da Frente 2, agora corrigida) continuam com 0 violações confirmadas.

**Achado colateral de higiene de projeto**: `or_opt_grupos_v2.py` (dependência ativa de
`ils_perturbacao_v5.py`) só existia numa pasta de trabalho temporária de sessão (fora de
`pcgtsp_comparison/`), nunca persistida no projeto versionado --- ou seja, o algoritmo final da
Frente 2 dependia de um arquivo fora do projeto, que só não quebrou porque essa pasta de trabalho
específica persistiu por acaso ao longo da sessão. Corrigido: arquivo persistido no projeto, e a
linha de `sys.path.insert` apontando para a pasta temporária removida de todos os módulos da Frente
2 que a tinham (`dp_selecao_cidade.py`, `ils_perturbacao.py`, `two_opt_grupos.py`,
`ils_perturbacao_v5.py`, `or_opt_grupos_v2.py`) --- sem essa remoção, o Python resolvia o import
para a versão ANTIGA (sem o fix) na pasta temporária, por ordem de `sys.path`, mascarando a própria
correção na primeira tentativa de teste (erro `TypeError: got an unexpected keyword argument
'raiz'`).

### 29.5 A correção

Nova função `_ordem_e_factivel_ciclica(ordem, pares, raiz)` em `heuristica_direta_pcgtsp.py`:
rotaciona `ordem` para `raiz` ficar no índice 0, depois delega para `_ordem_e_factivel` original
(não modificada, para não arriscar efeito colateral em outros usos do `heuristic_core.py`). Mesma
lógica para contagem de violações (`_viol_ciclica`, aplicada por componente conexo, não sobre a
lista global concatenada --- correção correlata: `tour_total` concatena cidades de componentes
DIFERENTES quando o grafo de grupos é desconexo, e a violação precisa ser checada por componente,
com a raiz DAQUELE componente, não globalmente). Assinatura de `or_opt_uma_rodada`,
`two_opt_uma_rodada` e `double_bridge` ganhou o parâmetro `raiz`, propagado desde
`resolver_com_ils_v5` (onde `raiz` já existia, calculada por componente) através de
`_otimizar_ate_convergir`. Aplicado também, por consistência (não crítico para os números finais,
que passam por `ils_perturbacao_v5.py`), em `heuristica_direta_pcgtsp.resolver_direto` e em
`dp_selecao_cidade.resolver_com_dp`.

### 29.6 Re-verificação e re-execução completa

`ESC07` pós-fix: as 5 seeds convergem, DETERMINISTICAMENTE, para FO=1730,0 --- exatamente igual ao
PCGLNS (empate), consistente com a cota do CP-SAT (bound=1639 < 1730, sem contradição) e com o
`LB=1726`/`UB=1730` do repositório `PCGTSP-BnB` descartado na Seção 28.2 --- a "contradição" que
motivou descartar aquele repositório era, com quase certeza, o NOSSO bug, não um erro deles. Isso
inverte a conclusão da Seção 28.2: os bounds do `PCGTSP-BnB` devem ser reconsiderados como
potencialmente confiáveis, não descartados --- ainda não re-verificados a fundo nesta rodada, fica
como item em aberto (ver Seção 29.8).

Re-executadas as 33 instâncias × 5 seeds (165 execuções) do zero --- não remendadas. Script
`pcgtsp_comparison/rerun_chunk.py <inicio> <fim> <saida.csv>`, rodado em ~18 chamadas de bash
encadeadas (limite de 45s por chamada exigiu quebrar em pedaços; um chunk, índices 30-33, foi morto
por timeout antes de escrever o CSV --- como o script só grava no final, não deixou saída parcial;
detectado por arquivo ausente e refeito em 3 sub-chunks de 1 instância cada). Verificação
independente em TODA execução: custo recomputado do zero por soma bruta de matriz bate exato com o
FO reportado (diff máximo = 0,0 nas 165), 0 violações (contador interno E `_viol_ciclica`
independente), 0 duplicatas/grupos faltando. Arquivos: `pcgtsp_comparison/rerun_pos_fix_33x5_RAW.csv`,
`pcgtsp_comparison/variancia_5seeds_33_instancias_POS_FIX_RESUMO.csv`,
`pcgtsp_comparison/frente2_estratificada_POS_FIX.csv`.

**Números definitivos, substituindo TUDO que veio antes desta data para a Frente 2:**
- Gap médio: **+12,54%** (era +8,79%) --- mediana **+4,65%** (era +5,60%).
- Vitórias: **0/33** (era 6/33) --- 2 empates exatos (`ESC07`, `ESC12`), 31 derrotas.
- Todas as 6 "vitórias" antigas (`ESC07` -14,97%, `ESC12` -6,12%, `br17.10` -25,58%, `ESC25`
  -3,79%, `ry48p.1` -0,99%, `p43.4` -0,05%) eram artefato do bug --- nenhuma sobrevive.
- `p43.2` deixou de ser bimodal (5 seeds convergem para ~94% consistentemente, desvio de 0,24 pp)
  --- o "escape" que parecia bimodal dependia do próprio bug. `p43.3` continua genuinamente
  bimodal (2/5 seeds escapam para ~0%, 3/5 ficam em ~93%) --- achado que sobrevive à correção.
- Estratificação por tamanho (fechamento de #72, Seção 28.1): o padrão qualitativo se mantém
  (menor gap nas instâncias pequenas, maior nas muito grandes) mas SEM vitória em nenhuma faixa ---
  pequenas +2,21% médio (era -11,67%), médias +17,24%, grandes +5,25%, muito grandes +23,39%
  (praticamente igual à leitura antiga de +23%, essa parte do achado sobrevive).
- Significância estatística (fechamento de #70, Seção 27.4): agora `r=+1,00` (era +0,69) --- o
  maior effect size não-paramétrico possível, já que não há mais nenhuma vitória misturada com as
  derrotas. p=1,2×10⁻⁶, IC 95% bootstrap [+6,59%, +19,94%].

Documentado em `resultados_consolidados_heuristica.md`: nova Seção 4.0-bis (relato completo da
correção), Seções 4.2-bis/4.2-ter/4.2-quater/4.2-quinquies/4.3/4.4 atualizadas, Seção 5 com as 4
entradas descartadas (as 6 vitórias antigas, a leitura antiga de estratificação, a bimodalidade de
`p43.2`, e o effect size antigo de Frente 2).

### 29.7 O que isso significa para o pedido do Carlos ("resultados não satisfatórios, melhorar as abordagens")

Este achado chegou no meio de um pedido do Carlos, feito durante a implementação do CP-SAT, para
melhorar os resultados ("Mas não estamos ficando com resultados satisfatórios, é hora de
melhorarmos as nossas abordagens e tentarmos conseguir valores melhores também"). A relação é
direta: o baseline real da Frente 2 é mais fraco do que se pensava (0/33, não 6/33) --- não porque
a heurística piorou, mas porque o número anterior estava inflado por um bug que permitia
"trapacear" a precedência. Isso muda a prioridade: antes fazia sentido perguntar "vale a pena
melhorar uma frente que já ganha em 6/33 e é majoritariamente compreendida"; agora a pergunta é
mais urgente, porque o piso real é mais baixo.

Um ângulo novo, específico, que só faz sentido notar DEPOIS da correção: a checagem antiga, ao ser
mais permissiva (incorretamente), também tornava a VIZINHANÇA de busca efetivamente maior (mais
movimentos "passavam" pela checagem, mesmo violando Π de verdade); com a checagem correta, a
vizinhança real explorada pelos mesmos operadores (Or-opt, 2-opt, double-bridge) pode estar mais
pobre do que o desempenho antigo sugeria --- ou seja, não está garantido que os operadores atuais,
agora operando sobre o espaço de busca genuinamente factível (menor), continuem tão eficazes quanto
pareciam. Isso aponta para uma direção concreta de melhoria ainda não tentada: um operador de busca
local desenhado especificamente para se mover dentro do espaço cíclico-com-precedência (em vez de
gerar candidatos livremente e descartar os que violam Π), o que devolveria à busca uma vizinhança
efetiva do mesmo tamanho que antes, mas composta só de movimentos genuinamente válidos.

**Não investigado ainda nesta rodada** --- candidato natural para a próxima tarefa, com o aval do
Carlos sobre prioridade frente aos outros itens em aberto (#71 conclusão, #74 consolidação).

### 29.8 Estado ao final desta rodada

O bug foi encontrado, isolado, corrigido, e todos os 165 resultados da Frente 2 foram re-executados
e re-verificados de forma independente (0 anomalias). Documentação em
`resultados_consolidados_heuristica.md` está consistente com os números corrigidos. Itens que ficam
explicitamente em aberto para a próxima rodada:

1. **Re-avaliar os bounds do `PCGTSP-BnB`** (Seção 28.2) à luz da correção --- a rejeição original
   foi baseada numa contradição que agora sabemos ser nosso bug, não deles; possivelmente ainda dá
   pra usar como segundo baseline exato para #71, sem precisar terminar a implementação CP-SAT para
   as 33 instâncias completas.
2. **Estender o CP-SAT** (hoje só testado em `ESC07`) às demais instâncias pequenas da PCGTSPLIB
   para uma tabela de gap-para-ótimo/cota, fechando #71 de fato com um solver auditado por nós
   mesmos.
3. **Melhoria algorítmica da Frente 2** (pedido do Carlos, Seção 29.7) --- ainda não iniciada.
4. Tarefa #74 (consolidação dos 5 gaps) precisa ser re-escopada: o fechamento de #70/#72 já
   reportado nas Seções 27.4/28.1 ficou stale com a correção desta seção e precisa apontar para os
   números novos (já feito na documentação, mas vale conferir na consolidação final antes de
   retomar a escrita do artigo).

## 30. Fechamento de #71/#79/#80/#81/#82 (07/08/2026) — segundo baseline + melhoria algorítmica

Carlos: "Siga ambas melhorias paralelamente ou em sequência" — resposta ao relato da Seção 29,
autorizando prosseguir tanto na reavaliação do segundo baseline (item 1 da Seção 29.8) quanto na
melhoria algorítmica da Frente 2 (item 3). Executados em sequência (um agente, sem paralelismo
real disponível), começando pelo mais barato.

### 30.1 Segundo baseline (#79/#80) — fechado

Reavaliados os bounds do `PCGTSP-BnB` (descartados na Seção 28.2) contra os dados corrigidos: 0/32
violações tanto do PCGLNS quanto da heurística corrigida (melhor de 5 seeds) contra o `LB` alegado
— checagem mais forte que a original (que só comparava 1 instância contra a heurística AINDA COM
BUG). Confirma a suspeita da Seção 29.6: os bounds sempre estiveram corretos, a contradição
original era nosso bug. Estendido o CP-SAT (Seção 29.1) a mais 4 instâncias pequenas (`ESC12`,
`br17.10`, `br17.12`, `ESC25`), achando e corrigindo no processo a MESMA classe de bug (rotação
cíclica não tratada) no verificador independente do próprio script CP-SAT — o tour reconstruído
pelo solver não necessariamente começa no grupo inicial, e a checagem de Π original comparava
índice bruto. `ESC07` ganhou prova própria de otimalidade (CP-SAT `OPTIMAL`, obj=bound=1730).
Combinando as duas fontes: 6 instâncias com ótimo comprovado ou a <0,4% dele, heurística a 0-4,65%
do ótimo em todas. Fecha a Tarefa #71 com a demonstração que o Carlos pediu ("mostrar que a
heurística chega na ou próximo à otimalidade nas instâncias menores"), sem depender de nenhuma
fonte não auditada. Detalhe completo: `resultados_consolidados_heuristica.md`, Seções 4.2-quinquies
(reavaliação B&B) e 4.2-sexies (tabela de 6 instâncias). Arquivos:
`pcgtsp_comparison/segundo_baseline_bnb_POS_FIX.csv`, `rodar_cpsat_lote.py`/`cpsat_lote_pequenas.csv`,
`segundo_baseline_otimalidade_pequenas.csv`.

### 30.2 Melhoria algorítmica (#81/#82) — fechado, resultado forte

Diagnóstico: os operadores da Frente 2 (Or-opt/2-opt/double-bridge) seguiam o padrão "gerar
candidato, checar Π depois, descartar se inválido" — cada checagem custa O(n+|pares|), pago mesmo
quando o candidato acaba rejeitado (a maioria dos casos). Desenhados 3 operadores nesta rodada
(`pcgtsp_comparison/busca_local_v3.py`) que computam DIRETAMENTE o conjunto de movimentos
Π-factíveis a partir dos pares de precedência, eliminando o desperdício:

- **Or-opt v3**: janela de inserção `[L,R]` calculada dos predecessores/sucessores diretos do
  grupo sendo movido (mover 1 grupo só arrisca pares que o envolvem).
- **2-opt v3**: `limite[i]` pré-computado por sweep O(n+|pares|) — maior `j` seguro por posição
  inicial `i` (reverter `[i,j]` só arrisca pares com AMBOS os extremos dentro do segmento).
- **Double-bridge v2**: checagem O(|pares|) direta (o padrão `A+C+B+D` só arrisca pares com um
  extremo em `B` e outro em `C`), em vez de rotacionar e checar a lista inteira a cada tentativa.

**Bug achado e corrigido durante a validação** (mesma classe do bug da Seção 29, pego pelo mesmo
processo — nunca aceitar "0 violações" num teste pequeno sem reproduzir em escala real): testes
isolados por instância pareciam limpos, mas rodar o ILS completo (3s) em `p43.2` e checar com
`_viol_ciclica` a cada passo (não só no final) achou 13 violações no passo 213. Isolado ao 2-opt
v3: uma reversão `[i=0,j=4]` movia o próprio grupo-raiz (que estava no índice 0) para outra
posição, invalidando a premissa de "posição 0 = âncora fixa" usada para calcular `limite[]`.
Mesmo padrão da Seção 29.3 (drift do ponto de ancoragem cíclica), agora dentro do operador novo.
Corrigido: 2-opt v3 nunca inclui o índice 0 no segmento revertido (mesma escolha já feita no
Or-opt v3, que nunca realoca a própria raiz) — sem perda real de vizinhança (a raiz ainda ganha
vizinhos novos via os OUTROS grupos se movendo para os índices 1/n-1).

**Resultado, mesmo orçamento de tempo do v5 (comparação justa com PCGLNS preservada), 165
execuções com verificação independente completa (0/165 violações, diff de custo zero):**

| Métrica | v5 (06/08) | v6 (07/08) |
|---|---|---|
| Gap médio vs. PCGLNS | +12,54% | **+7,11%** |
| Gap mediano | +4,65% | **+3,47%** |
| Vitórias | 0/33 | **1/33** (`ft70.4`) |
| Melhor ou igual ao v5 | — | 32/33 |

Maior ganho exatamente na faixa antes mais fraca (muito grandes, ≥80 grupos: +23,39%→+11,04%),
confirmando a hipótese de que o gargalo era escassez de iterações, não limite estrutural do
método. Única regressão: `ESC25` (+0,83 pp, sem violação — variância de trajetória de busca, RNG
consumido em ordem diferente pelos novos operadores). Achado lateral notável: `p43.2` voltou a
ficar bimodal, mas agora numa proporção favorável (3/5 seeds escapam pra perto do ótimo, contra 0/5
no v5) — a vizinhança mais barata consegue escapar do platô ruim com mais frequência.

Detalhe completo: `resultados_consolidados_heuristica.md` Seção 4.5 (agora a referência oficial
para a Frente 2 no artigo). Arquivos: `pcgtsp_comparison/busca_local_v3.py`,
`ils_perturbacao_v6.py`, `rerun_v6_chunk.py`, `rerun_v6_33x5_RAW.csv`,
`variancia_5seeds_33_instancias_v6_RESUMO.csv`, `frente2_estratificada_v6.csv`,
`significancia_estatistica_v6.csv`.

## 31. Segundo bug no Or-opt v3 + expansão para 10 seeds (Tarefa #84/#85, 07/08/2026)

Carlos: "Vamos primeiro para os itens em aberto, verificando possíveis bugs e melhorias" —
resposta aos 2 itens deixados em aberto na Seção 30.2 (regressão isolada do `ESC25`; faixa
"médias" ainda com +9,95% de gap). Investigação de ambos, nessa ordem (bug primeiro).

### 31.1 Metodologia da investigação: comparação determinística v2 vs. v3

Em vez de só re-rodar o ILS estocástico (que mistura efeito de operador com efeito de sorte de
seed), comparado Or-opt v2 vs. v3 e 2-opt v2 vs. v3 a partir do MESMO ponto de partida, convergência
completa sem nenhuma aleatoriedade (sem double-bridge). Lógica: se as vizinhanças fossem
equivalentes, os dois deveriam convergir pro mesmo ótimo local (module tie-break); se não
convergirem, alguma das duas versões está descartando movimentos que a outra aceita.

**Resultado: não convergiram.** Em `ESC25`, `ESC47`, `prob.100`, o v2 achava um ótimo local
estritamente melhor que o v3 partindo do mesmo lugar — sinal de bug silencioso no v3 (não aparece
como violação de Π, só como qualidade pior — exatamente o tipo de coisa que só checagem de
violação não pega, por isso a comparação direta contra v2 foi necessária).

### 31.2 Causa raiz: Or-opt v3 nunca tentava mover o próprio grupo-raiz

Rastreado (log de movimentos aceitos) o primeiro passo que o v2 aceita em `ESC25`: mover a PRÓPRIA
RAIZ (delta=-639, o maior ganho isolado de toda a convergência). O Or-opt v3 (Seção 30.2) nunca
tentava isso, sob a premissa de que não perderia vizinhança real (outros grupos ocupando os
mesmos vizinhos da raiz cobririam o mesmo efeito). **Premissa refutada**: mover a raiz muda o
PONTO DE CORTE do ciclo usado pra interpretar Π, o que pode inverter a ordem aparente de OUTROS
pares que não têm nada a ver com a raiz (contra-exemplo construído: ciclo `raiz,X,Y,Z` — mover a
raiz pra entre `Y` e `Z`, re-rotacionar, dá `Z,X,Y` — a ordem de `X` e `Z` inverteu). Por isso a
"janela direta" (seguramente válida pra qualquer OUTRO grupo, cujo deslocamento só afeta pares que
o envolvem) não é segura pra raiz — ela exige a checagem exaustiva original.

**Fix**: Or-opt v3 trata a raiz como caso especial (testa todas as posições com a checagem
exaustiva `_ordem_e_factivel_ciclica`, não a janela), mantendo a janela rápida pros outros `n-1`
grupos. Depois do fix: `ESC25`/`ESC47` — v3 igual ou melhor que v2 a partir do mesmo ponto (era
pior antes); os 8 outros casos testados (incluindo os bimodais) — idênticos, 0 regressão.

### 31.3 Achado colateral: 5 seeds é pouco para instâncias bimodais

Com o fix aplicado, uma primeira leitura com 5 seeds mostrou o gap AGREGADO da Frente 2 piorando
(+8,15% em vez de +7,11%) — contraintuitivo, já que o fix só ADICIONA movimentos (superconjunto
estrito da vizinhança). Isolado: o efeito vinha quase todo de `p43.2` — 1 seed em 5 mudou de bacia
(boa→ruim) porque o algoritmo mudou e consome a sequência de números aleatórios do double-bridge
em ordem diferente, não porque o fix piorou algo. Rodadas mais 5 seeds (10 no total pra todas as
33; 15 pras 3 mais voláteis: `p43.2`, `ESC47`, `ESC25`): o gap estabiliza em **+7,90% médio /
+3,45% mediana** — a MEDIANA (mais robusta a outlier) fica estatisticamente igual ao resultado
pré-fix (+3,47%); a média sofre um pouco pela chance residual de `p43.2`/`p43.3` caírem na bacia
ruim nesta amostra. `ESC25` isolado, com 15 seeds: média 1.475,9 — virtualmente idêntica à do v5
(1.476,6), confirmando que a "regressão" de 5 seeds era majoritariamente ruído de amostra pequena.

**Decisão: manter a versão corrigida** (raiz incluída) — é estritamente mais completa/correta, a
mediana não piora, e reverter por causa de uma média um pouco pior numa amostra pequena seria
otimizar pro número errado. 330 execuções extras nesta investigação, 0 violações em todas.

### 31.4 Decomposição da faixa "médias" (Tarefa #85)

Com os dados de 10 seeds, reestratificado por tamanho: faixa médias (21-50 grupos, n=12) tem gap
médio de +12,53% — mas excluindo `p43.2`/`p43.3`/`ESC47` (3 das 12), as outras 9 têm gap médio de
só **+1,21%** (mediana +0,67%), praticamente no teto. As 3 excluídas têm gap médio de **+46,50%**
entre elas. Não é uma fraqueza distribuída da faixa — é 9 instâncias bem resolvidas e 3 casos
difíceis (2 deles bimodais) puxando a média. Confirma a hipótese levantada antes de investigar.

### 31.5 Números finais e itens que continuam em aberto

| Métrica | v5 (06/08) | v6 primeira versão (07/08, 5 seeds) | v6 final (07/08, 10 seeds, pós 2º fix) |
|---|---|---|---|
| Gap médio | +12,54% | +7,11% | **+7,90%** |
| Gap mediano | +4,65% | +3,47% | **+3,45%** |
| Vitórias | 0/33 | 1/33 | 1/33 |

Detalhe completo: `resultados_consolidados_heuristica.md` Seção 4.5-bis (agora a referência
oficial). Arquivos: `pcgtsp_comparison/rerun_v6_seeds59.py`, `extra_seeds_volateis.csv`,
`rerun_v6_10seeds_FULL.csv`, `variancia_10seeds_33_instancias_v6_RESUMO.csv`,
`frente2_estratificada_v6_10seeds.csv`.

Não resolvido nesta rodada, candidatos naturais pra uma próxima: (i) `p43.2`/`p43.3` são bimodais
por razão ainda não identificada — um mecanismo de escape mais deliberado (múltiplos restarts de
pontos de partida diferentes, não só perturbação a partir do melhor encontrado) é a ideia mais
óbvia, não implementada; (ii) `ESC47` não parece bimodal (espectro contínuo por seed) — causa do
gap residual ali não investigada a fundo; (iii) o mesmo tipo de comparação determinística v2-vs-v3
usada aqui poderia valer a pena rodar no 2-opt/double-bridge isoladamente (só o Or-opt foi
confirmado ter esse bug especificamente; 2-opt e double-bridge passaram nos testes feitos, mas não
com o mesmo nível de exaustividade que revelou o bug do Or-opt).

### 31.6 Estado ao final desta rodada

Os 2 itens em aberto da Seção 30.3 estão fechados: um bug real foi encontrado (2º desta sessão na
Frente 2, mesma classe do bug crítico original — "mover o ponto de ancoragem do ciclo tem efeitos
não-óbvios sobre pares não relacionados") e corrigido; a regressão do `ESC25` foi explicada
(majoritariamente ruído de amostra); a faixa "médias" foi decomposta e a causa do gap residual
identificada (3 instâncias específicas, não uma fraqueza distribuída). Número atual definitivo da
Frente 2: +7,90% médio / +3,45% mediana, 1/33 vitórias.

### 30.3 Estado ao final desta rodada

As 5 lacunas originais do plano de desenvolvimento (Seção 27) estão todas fechadas, incluindo #71
(que ficou pendente até esta rodada). Além disso, o pedido explícito do Carlos por melhores
resultados na Frente 2 foi atendido com um ganho substancial e verificado (gap quase pela metade).
Itens que ficam para uma rodada futura, nenhum bloqueando a retomada da escrita: (i) tentar
melhorar ainda mais a faixa "médias" (ainda +9,95% de gap, a segunda pior); (ii) recalcular a
tabela de otimalidade da Seção 4.2-sexies com os números v6 (deve encolher os gaps ainda mais);
(iii) investigar `ESC25` com mais seeds para confirmar que a regressão é só variância; (iv) Tarefa
#74 (consolidação final dos 5 gaps) — ainda não formalmente executada como um passo próprio, mas
o conteúdo já está consolidado nesta seção e na Seção 4.5/4.2-sexies de `resultados_consolidados_
heuristica.md`.

## 32. Terceiro bug (2-opt v3) + verificação do double-bridge (Tarefa #87, 07/08/2026)

Carlos: "Vamos deixar algo consolidado aqui, só iremos partir para a escrita quando os resultados
estiverem realmente sólidos e melhores. [...] vamos testar o máximo de mecanismo e testes para
melhorar os resultados [...] Continue executando e documentando atualizadamente." — instrução
padrão a partir de agora: escrita PAUSADA indefinidamente, sprint aberto de melhoria contínua,
documentação incremental (não em lote no fim). Em resposta, retomado o item deixado explicitamente
em aberto na Seção 31.5(iii): rodar a mesma comparação determinística v2-vs-v3 no 2-opt e no
double-bridge, com o mesmo nível de exaustividade que revelou o bug do Or-opt.

### 32.1 2-opt v3 tinha o mesmo bug do Or-opt (3º da mesma classe)

Comparação determinística (2-opt v2 vs. v3 isolado, sem Or-opt nem double-bridge, mesmo ponto de
partida, convergência completa) rodada nas 33 instâncias (antes só ~24 tinham sido checadas
informalmente). **Resultado: 5/33 divergências** (`ESC07`, `ESC25`, `ESC63`, `ft53.1`, `ft53.4`),
sempre v3 estritamente pior que v2 — mesma assinatura do bug do Or-opt (Seção 31.2).

Causa raiz: o 2-opt v3 excluía qualquer segmento revertido que incluísse a posição da raiz
(`i=0`) — decisão tomada durante o PRIMEIRO fix desse operador (o que corrigiu o bug original de
ancoragem, Seção 30.2/4.5), sob a mesma premissa "excluir a raiz não perde vizinhança real" nunca
comprovada pro 2-opt, só assumida por analogia com o raciocínio (correto, esse sim) sobre os OUTROS
grupos. Refutada da mesma forma que no Or-opt.

**Fix:** `i=0` volta a ser permitido, tratado como caso especial com a checagem exaustiva
`_ordem_e_factivel_ciclica` (o atalho `limite[]` não vale aí, porque assume âncora fixa e mover a
raiz muda o ponto de corte do ciclo) — mesmo desenho do fix do Or-opt.

### 32.2 Diferença crucial: não é bug de vizinhança restrita (prova formal de cobertura)

Depois do fix, a comparação isolada AINDA mostra divergência (5/33, conjunto diferente: `ESC07`,
`ESC12`, `ESC47`, `ESC63`, `kro124p.3`, sempre v3 pior). Isso poderia sugerir um 4º bug — mas a
investigação mostrou que não é: **prova formal** (contagem de pares de arestas-corte alcançáveis
como segmento contíguo `[i,j]` permitindo `i=0`, em TODAS as fases de rotação de um ciclo de teste)
confirma que a cobertura é idêntica (mesmo total, ex. 29/36 pra n=9) em qualquer fase — ou seja,
permitir `i=0` dá ao v3 acesso ao MESMO espaço completo de movimentos 2-opt que o v2, não importa a
rotação. A divergência residual é só ordem de escaneamento: v2 nunca re-rotaciona (sempre faz a
checagem cara, não precisa de âncora fixa), então sua "fase" deriva livremente a cada movimento
envolvendo a raiz; v3 precisa re-rotacionar de volta pra manter o atalho `limite[]` válido — isso
rotula `(i,j)` diferente entre os dois a partir do 2º movimento, o que basta pra first-improvement
(sensível a ordem por natureza) convergir a ótimos locais diferentes, sem que nenhum dos dois deixe
de explorar movimento nenhum. Diferente dos bugs #1 (drift de ancoragem, Seção 29-bis) e #2
(exclusão total da raiz no Or-opt, Seção 31.2), que eram restrições REAIS de vizinhança — este é
"apenas" path-dependence de busca local determinística, categoria bem diferente.

### 32.3 Validação empírica: pipeline completo, não a comparação isolada

Como o teste isolado não é representativo do uso real (Or-opt + 2-opt + double-bridge interleaved,
não 2-opt sozinho), rodada comparação PAREADA do pipeline ILS completo, mesmas seeds, 330 execuções
(33 instâncias × 10 seeds), fix vs. estado anterior:

| Métrica pareada | Valor |
|---|---|
| Execuções idênticas | 253/330 (77%) |
| Fix estritamente melhor / pior | 25 / 52 |
| Diferença média (FO) | +10,2 (irrelevante frente a FOs de milhares) |
| Wilcoxon (pares não-nulos, n=77) | p=0,029 |

Diferença estatística concentrada quase toda em `kro124p.3` (+259,9/seed) e `kro124p.4`
(+120,3/seed), parcialmente compensada por `kro124p.1` (−71,4/seed) e `ft53.2` (−34,4/seed) entre
outras. Efeito no headline: **+7,98% médio / +3,49% mediana** (era +7,90%/+3,45%) — mudança de
0,08pp e 0,04pp, mesmas 3 vitórias/empates (`ESC07`, `ESC12`, `ft70.4`), estratificação por
tamanho varia no máximo 0,82pp em qualquer faixa. **Decisão: adotar o fix por correção teórica**
(a exclusão anterior não tinha mais justificativa válida), não por ganho empírico líquido — o
efeito é comprovadamente pequeno e não-sistemático (garantido pela prova de cobertura completa da
Seção 32.2), então a troca não arrisca nada do que já foi reportado.

### 32.4 Double-bridge: confirmado correto, sem fix necessário

Checagem direta: comparar a condição rápida `cruza` de `double_bridge_v2` (O(|pares|)) contra a
checagem exaustiva `_ordem_e_factivel_ciclica` aplicada à ordem candidata A+C+B+D, nas duas
direções (não só "nunca aceita inválido" — também "nunca rejeita válido", o padrão dos 2 bugs
anteriores). 9.642 triplas de corte amostradas nas 33 instâncias (amostra independente, não só as
poucas triplas que a função tentaria por sorte). **Resultado: 100,0000% de concordância exata**,
nas duas direções — 0 falsos negativos, 0 falsos positivos. Explicação estrutural (não só
empírica): um par com uma ponta em B e outra em C sempre é violado pela troca A+C+B+D (a ordem
relativa de qualquer par cruzando os dois blocos necessariamente se inverte quando B e C trocam de
posição); a condição simétrica é estruturalmente impossível para uma entrada já factível. Dos 3
operadores da Seção 30.2, o double-bridge é o único que não precisou de nenhum fix nesta rodada.

### 32.5 Estado ao final desta rodada

Tarefa #87 concluída: dos 3 operadores da busca local v3, 2 tinham a mesma classe de bug (exclusão
desnecessária da raiz) e foram corrigidos (Or-opt na Seção 31, 2-opt aqui); o 3º (double-bridge)
foi verificado livre dela, com prova de equivalência exata. Número atual definitivo da Frente 2:
**+7,98% médio / +3,49% mediana, 1/33 vitória, 2/33 empates** — mudança negligenciável frente à
Seção 31, mas agora sem nenhuma exclusão de vizinhança sem justificativa nos 3 operadores.

Detalhe completo: `resultados_consolidados_heuristica.md` Seção 4.5-ter (referência oficial).
Arquivos: `pcgtsp_comparison/busca_local_v3.py` (fix do 2-opt, mesmo arquivo do Or-opt),
`rerun_v6_10seeds_FULL_pos2optfix.csv`, `variancia_10seeds_33_instancias_v6_pos2optfix_RESUMO.csv`,
`frente2_estratificada_v6_pos2optfix_10seeds.csv` — fonte oficial atual, substituindo os arquivos
sem o sufixo `pos2optfix`.

Itens que continuam em aberto (Tarefas #88/#89/#90/#91, nenhum bloqueia decisões já tomadas —
escrita segue pausada até novo aviso do Carlos): mecanismo de escape de bimodalidade pra
`p43.2`/`p43.3` (provável maior alavanca ainda não puxada); causa do gap residual de `ESC47`
(não-bimodal, espectro contínuo); operadores adicionais (3-opt limitado, Or-opt de blocos);
recálculo da tabela de otimalidade da Seção 4.2-sexies com os números v6 atuais.

## 33. Mecanismo de escape de bimodalidade — resolve p43.3, não resolve p43.2 (Tarefa #89, 07/08/2026)

Retomado o item de maior potencial listado na Seção 32.5: `p43.2`/`p43.3` bimodais, ~56% de gap
cada, provável maior alavanca ainda não puxada.

### 33.1 Diagnóstico: a descida determinística já cai na bacia ruim

Antes de desenhar o mecanismo, checado onde a descida inicial (Or-opt+2-opt até convergência, SEM
nenhuma perturbação — determinística, igual para toda seed) cai. Resultado: `p43.2`→44.764,
`p43.3`→67.009 — pior que a própria "bacia ruim" pós-perturbação (~44.300-44.700). Ou seja, a bacia
boa NUNCA é alcançada pela construção determinística — só por alguma sequência de perturbações
double-bridge com sorte específica. Como o ILS é elitista (só aceita estritamente melhor que o
`ordem_melhor` corrente), a primeira perturbação que acha algo na bacia ruim (melhor que a descida
crua) ancora a busca ali — um só "lance de dados" comprometido cedo, não vários independentes.
Isso reframa o problema: não é sobre "pontos de partida diversos", é sobre se a sequência de
perturbações (dependente da seed) tentada dentro do orçamento de 3s inclui, por sorte, uma "ponte"
específica entre as duas bacias.

### 33.2 Duas tentativas de mecanismo

**v7 (kick escalado, NÃO adotada):** em vez de 1 double-bridge por tentativa, aplicar `forca`
cortes em sequência (sem reotimizar entre eles) — `forca` cresce a cada N falhas seguidas sem
melhora, parte do ponto CORRENTE. Testado em `p43.2`/`p43.3`: não ajudou (`p43.2` ficou em 3/10 na
bacia boa, igual ou pior que a v6 original) — mesmo um kick mais forte ainda parte de um ponto já
comprometido pela ancoragem elitista, não resolve o problema de raiz.

**v8 (restart periódico, ADOTADA):** em vez de kickar mais forte a partir do corrente, a cada N
falhas consecutivas a busca abandona o ponto de trabalho e volta a perturbar a partir da descida
inicial CRUA — um "lance de dados" novo e independente a cada restart, preservando sempre o melhor
global já visto (`fo_melhor` nunca piora por causa de um restart). Varredura de N (5 a 60): `p43.3`
robusto em qualquer configuração (6-8/8 seeds na bacia boa); `p43.2` sensível e sempre fraco (0-3/8,
pior em N pequeno). Varredura em instâncias maiores (`kro124p.4`, `ft70.2`) mostrou que N pequeno
(muitos restarts) custa refino contínuo nessas instâncias — **N=40 escolhido** como equilíbrio:
preserva quase todo o ganho de `p43.3`, reduz o dano colateral em instâncias grandes.

### 33.3 Resultado: ganho líquido real, mas `p43.2` continua sem solução

Comparação pareada completa (330 execuções, 10 seeds × 33 instâncias, mesmas seeds, v8 vs. v6
pós-fix-2opt — Seção 32):

| Métrica pareada | Valor |
|---|---|
| Diferença mediana (FO) | 0,00 |
| Wilcoxon (pares não-nulos, n=234) | p=0,56 — não detectável a nível de execução individual |
| Maior efeito individual | `p43.3`: −10.682,9/seed (dominando a soma) |
| Segundo maior efeito | `p43.2`: **+2.172,3/seed (piora)** |

A mediana pareada zero + Wilcoxon não significativo confirmam: `v8` não muda o comportamento
típico do algoritmo — só afeta fortemente os casos bimodais, positivamente num (`p43.3`),
negativamente no outro (`p43.2`). Efeito agregado (headline): gap médio +7,98%→**+6,59%** (melhora
~1,4pp), gap mediano +3,49%→+3,61% (piora 0,12pp, dentro do ruído de 2 instâncias de altíssima
variância), vitórias/empates 2→**3** (`ESC07`, `ESC12`, `br17.10` — `ft70.4` deixa de ser vitória).
`p43.3` isoladamente: 55,66%→**9,45%** de gap (redução de 6× — o maior ganho absoluto numa única
instância desta rodada inteira). Faixa "médias" (estratificação por tamanho): +12,58%→**+9,26%**.

**Decisão: adotar `v8` como resultado oficial.** Ganho líquido real na métrica headline (média),
mediana essencialmente estável, 0 aumento de risco (0 violações em 330 execuções adicionais),
32/33 instâncias ainda ≥ v5. `p43.2` continua um problema genuinamente em aberto — mesmo mecanismo,
mesma varredura de parâmetro, não funciona para ela. Hipótese não testada: a "parede" entre bacias
pode ter geometria/largura diferente nas duas instâncias (candidato pra investigação futura:
comparar estrutura dos pares de precedência de `p43.2` vs. `p43.3`).

### 33.4 Estado ao final desta rodada

Tarefa #89 PARCIALMENTE concluída: mecanismo de escape desenhado, testado (2 variantes) e um deles
adotado por ganho líquido real e verificado. `ESC47` e `p43.2` são agora os 2 únicos casos difíceis
remanescentes da Frente 2 (média +45,99% entre eles; as outras 31 instâncias operam a +4,05% em
média — decomposição da Seção 4.5-bis atualizada). Número atual definitivo da Frente 2:
**+6,59% médio / +3,61% mediana, 3/33 vitórias/empates**.

Detalhe completo: `resultados_consolidados_heuristica.md` Seção 4.5-quater (referência oficial).
Arquivos: `pcgtsp_comparison/ils_perturbacao_v7.py` (kick escalado, não adotado — mantido como
registro de mecanismo tentado e descartado), `ils_perturbacao_v8.py` (restart periódico, adotado),
`rerun_v8_10seeds_FULL.csv`, `variancia_10seeds_33_instancias_v8_RESUMO.csv`,
`frente2_estratificada_v8_10seeds.csv` — fonte oficial atual.

Itens que continuam em aberto (Tarefas #88/#90, nenhum bloqueia decisões já tomadas — escrita
segue pausada até novo aviso do Carlos): causa de `p43.2` não responder ao mesmo mecanismo que
resolveu `p43.3`; causa do gap residual de `ESC47`; operadores adicionais (3-opt limitado, Or-opt
de blocos).

**Tarefa #91 (recálculo da tabela de otimalidade da Seção 4.2-sexies com os números v8) →
concluída** logo em seguida nesta mesma rodada: com os números atuais (10 seeds, pós todos os fixes
+ mecanismo de escape), o gap máximo nas 6 instâncias com ótimo (quase-)provado cai de 4,65% para
**2,53%**, com 4 das 6 (era 2) batendo o ótimo exatamente no melhor-de-N. Detalhe:
`resultados_consolidados_heuristica.md` Seção 4.2-sexies (tabela atualizada in-place).

## 34. Or-opt de bloco + correção da faixa "muito grandes" — ganho amplo, nova troca p43.2↔p43.3 (Tarefas #90/#92, 07/08/2026)

Diretiva do Carlos, elevando a régua explicitamente: **"vamos continuar melhorando os resultados,
porque o mínimo necessário é que a heurística pelo menos empate com o PCGLNS"**. Estado de partida:
`v8` (Seção 33), +6,59% médio, só 3/33 vitórias/empates — longe do empate.

### 34.1 Diagnóstico da Tarefa #92: densidade de precedência, não tamanho

A faixa "muito grandes" (n_grupos≥80) tinha o pior gap médio (+11,21%). Hipótese testada: será que
é o TAMANHO que importa, ou outra coisa? Comparando `kro124p.1/2/3`/`prob.100`/`rbg109a` (ruins)
contra outras instâncias grandes que já operam bem, o padrão foi densidade de pares Π relativa ao
número de grupos: instâncias com Π ESPARSO têm um espaço de ordens factíveis enorme (pouca coisa é
proibida), e o Or-opt de 1 grupo por vez não é suficientemente potente pra explorar esse espaço no
orçamento de 3s. Instâncias com Π DENSO, mesmo grandes, já ficam bem restritas e portanto mais
fáceis. Isso aponta pra necessidade de um movimento estruturalmente maior, não mais tempo/mais do
mesmo.

### 34.2 Operador novo: Or-opt de bloco

`or_opt_bloco_uma_rodada_v3` (`busca_local_v3.py`) generaliza o Or-opt de 1 grupo pra relocar um
BLOCO contíguo de `k` grupos (testado com `k=2`) numa única jogada. A janela `[L,R]` de posições
onde o bloco pode ser inserido é a UNIÃO das restrições de predecessor/sucessor de TODOS os membros
do bloco — como o bloco se move atomicamente, qualquer grupo externo restrito em relação a QUALQUER
membro do bloco restringe o bloco inteiro (não só a intersecção, que seria permissiva demais e
arriscaria factibilidade).

**Autoverificação encontrou um bug próprio** (`verificar_or_opt_bloco.py`): a 1ª implementação
tinha `break` logo após a 1ª melhoria em qualquer posição `i`, tornando-a "first-improvement" —
diferente da estratégia já verificada do `or_opt_uma_rodada_v3` (varredura COMPLETA de `i`, melhor
`j` por posição, SEM parar cedo). Descoberto comparando contra uma referência de força bruta: 13/15
instâncias divergiam, sempre com a versão rápida "melhor" — sinal de alerta que levou a rastrear
manualmente movimento-a-movimento em `ESC07`, revelando que a referência inicial usava outra
estratégia (erro na PRÓPRIA verificação, corrigido antes de confiar em qualquer conclusão).
Corrigido o `break` real na função; reverificado contra uma referência com estratégia IGUAL (mesma
varredura completa, só sem a janela `[L,R]`, testando todo `j` com checagem exaustiva de Π):
**0/16 divergências**.

### 34.3 v9: ganho amplo, mas quebra p43.3

Primeira integração (`ils_perturbacao_v9.py`): somar o Or-opt de bloco ao ciclo de otimização
INTEIRO — tanto a descida inicial quanto a reotimização pós-perturbação. Validação em 5
seeds/33 instâncias: 0 violações, ganhos grandes e amplos (`kro124p.1/2/3`, `prob.100`, `ESC47`,
`ESC25`, `ESC63` — todas muito mais perto do ótimo). Mas **`p43.3` regride de ~9/10 seeds na bacia
boa (`v8`) pra 0/5** — falha completa de escape.

Diagnóstico direto (não hipotético): rodada a descida inicial isoladamente, com e sem o bloco. Sem
bloco (v3): `p43.3`→67.009. COM bloco (v4): `p43.3`→45.177 — muito mais perto da bacia ruim
(~44.500). A descida com bloco "colapsa" perto do atrator errado antes mesmo da perturbação
começar, reduzindo a distância/liberdade que a perturbação aleatória precisa pra achar por acaso a
bacia boa distante (~23.100). `p43.2` não sofre do mesmo problema (a descida com/sem bloco dá o
MESMO ponto, 44.764 — o bloco não encontra nada extra a partir dali nessa instância específica).

### 34.4 v10: fix por desacoplamento

`ils_perturbacao_v10.py` desacopla qual otimizador computa CADA papel:
- `ordem_partida` (o ponto pro qual a busca reinicia após falhas consecutivas) usa o otimizador SEM
  bloco (`_otimizar_ate_convergir_v3`, o mesmo do `v8`) — preserva o ponto de partida "neutro" que
  permite o escape.
- A reotimização DENTRO do laço principal, após cada perturbação double-bridge, usa o otimizador COM
  bloco (`_otimizar_ate_convergir_v4`) — todo o poder de busca extra do v9, sem contaminar o ponto
  de restart.

Mesma cadência de restart do `v8` (40 falhas consecutivas). Teste-alvo (8 seeds, `p43.2`/`p43.3`/
`kro124p.1`/`kro124p.3`/`prob.100`) confirmou recuperação antes da validação completa: `p43.3`
volta a 5/8 na bacia boa, mantendo os ganhos de `kro124p.1/3`/`prob.100`.

### 34.5 Validação completa (330 execuções, 10 seeds × 33 instâncias)

0 violações, 0 diff_fo, sem grupos duplicados/faltando — mesmo padrão de verificação independente
usado a sessão inteira.

| Métrica agregada (vs. PCGLNS) | `v8` | `v10` |
|---|---|---|
| Gap médio | +6,59% | **+4,95%** |
| Gap mediano | +3,61% | **+1,51%** |
| Vitórias/empates | 3 (`ESC07`, `ESC12`, `br17.10`) | **6** (+ `ESC25`, `ESC63`, `p43.4`) |
| Faixa "muito grandes" (Tarefa #92) | +11,21% | **+7,60%** |
| Instâncias ≥ v8 | — | **28/33** (25 melhoram + 3 empatam) |

Comparação pareada (330 execuções, mesmas seeds): diferença média −118,27/execução, Wilcoxon
p=1,37×10⁻¹⁰. Excluindo `p43.3` (única regressão >2pp): diferença média −389,12/execução,
p=5,18×10⁻¹³ — o ganho fica ainda MAIS forte sem ela, confirmando que não é um efeito concentrado
numa instância só (padrão oposto ao do `v8`, cujo ganho dependia quase inteiramente de `p43.3`).

Maiores ganhos individuais (gap%, `v8`→`v10`): `ESC47` 26,09%→**6,47%**, `p43.2` 65,88%→**37,83%**,
`prob.100` 10,49%→**2,25%**, `kro124p.3` 15,85%→**11,04%**, `kro124p.2` 17,50%→**13,57%**, `ESC25`
0,16%→**−4,70%** (passa a bater o PCGLNS).

Tabela de otimalidade (Seção 4.2-sexies, Tarefa #91 recalculada de novo): gap máximo (melhor-de-10)
cai de 2,53% pra **0,01%** nas 6 instâncias com ótimo (quase-)provado; `ESC25` agora bate o ótimo
exato no melhor-de-10 (não batia sob `v8`).

### 34.6 Contrapartida: p43.3 regride, troca de lugar com p43.2

`p43.3` piora de +9,45% (`v8`) pra **+46,43%** (`v10`), bacia boa caindo de 9/10 pra 5/10 seeds.
Simetricamente, `p43.2` melhora de 30% pra 60% de taxa de bacia boa. As duas instâncias são da
MESMA família (`p43`, mesmo tamanho, 43 grupos) e o mesmo ajuste (reotimização pós-perturbação mais
forte) parece deslocar o equilíbrio de escape entre elas em direções opostas — achado real, ainda
sem explicação estrutural. Não é o mesmo tipo de "bug" das Seções 31/32 (não há checagem incorreta
nem restrição de vizinhança injustificada; é um efeito genuíno de como um operador mais forte muda
a topologia de bacias de atração alcançáveis por perturbação aleatória).

**Ajuste na metodologia de relato**: `significancia_estatistica.py` mudou o critério de exclusão de
"só `p43.2`" (válido quando só ela permanecia bimodal-sem-solução sob `v8`) pra **"`p43.2` E
`p43.3`"** — ambas são historicamente bimodais; qual delas um mecanismo específico resolve é a
pergunta experimental em aberto, não uma propriedade fixa da instância. Excluindo as duas (n=31):
gap médio **+2,55%**, mediano **+1,40%** — a leitura mais favorável já obtida, mas ainda não é
empate com o PCGLNS.

### 34.7 Decisão e estado ao final desta rodada

**Adotado `v10` como resultado oficial da Frente 2** — ganho agregado grande, estatisticamente
robusto (mais forte ainda excluindo a única regressão relevante), `≥ v8` em 28/33 instâncias, 0
aumento de risco. Arquivos oficiais: `rerun_v10_10seeds_FULL.csv`,
`variancia_10seeds_33_instancias_v10_RESUMO.csv`, `frente2_estratificada_v10_10seeds.csv`.
Detalhe completo: `resultados_consolidados_heuristica.md` Seção 4.5-quinquies (referência oficial).

Tarefas #90 e #92 concluídas. **Meta do Carlos ("empatar com o PCGLNS") ainda NÃO atingida** — nem
mesmo excluindo as 2 bimodais (+2,55% médio, positivo). Itens em aberto pra próxima rodada:
- Entender e resolver a troca `p43.2`↔`p43.3` — candidato principal: um mecanismo de restart com
  MÚLTIPLOS pontos-âncora independentes (não só a descida crua original repetida), dando "tiros"
  genuinamente diferentes que não dependam de qual bacia a descida determinística favorece.
- Tarefa #88 (`ESC47`): melhorou muito como efeito colateral do Or-opt de bloco (26,09%→6,47%), mas
  a causa raiz específica nunca foi formalmente diagnosticada — vale entender se ainda há mais gap
  fechável ali.
- Estender Or-opt de bloco pra tamanho 3 (mais poder de busca, mesmo princípio); investigar 3-opt
  restrito especificamente nas instâncias de baixa densidade-Π que ainda têm gap de dois dígitos
  (`kro124p.1/2/3`).

## 35. Pool de âncoras diversificadas — recupera p43.3 sem perder p43.2 (Tarefa #93, 07/08/2026)

Ataque direto ao item mais concreto deixado em aberto pela Seção 34: por que o mesmo mecanismo de
restart (`v10`) melhora `p43.2` e piora `p43.3` na mesma proporção, e dá pra recuperar as duas ao
mesmo tempo?

### 35.1 Hipótese

Restart sempre para o MESMO `ordem_partida` dá "tiros" repetidos da MESMA região do espaço de
busca. Se a estrutura do problema perto dessa região específica favorece uma bacia (por acaso, uma
propriedade da geometria de cada instância), repetir o restart não corrige isso — só reforça o
mesmo viés a cada tentativa. A correção natural: diversificar de ONDE a busca reinicia, não só
QUANTAS VEZES.

### 35.2 Mecanismo: pool de âncoras, construção preguiçosa

`ils_perturbacao_v11.py`: mantém uma lista de âncoras candidatas pra restart. A âncora 0 é sempre
`ordem_partida` (idêntica ao `v8`/`v10` — preserva 100% do comportamento já validado como
fallback). A cada restart subsequente, ENQUANTO o pool tiver menos de 4 âncoras, gera uma nova:
aplica 2-5 double-bridges em sequência sobre `ordem_partida` (não sobre o ponto de trabalho
corrente — evita deriva descontrolada), reotimiza com o otimizador SEM bloco
(`_otimizar_ate_convergir_v3`, mesma lógica do `v10` de manter a âncora "neutra"/escapável), e
adiciona ao pool. Restarts depois que o pool enche ciclam pelas âncoras já construídas
(round-robin, `pool[n_restarts % len(pool)]`).

**Custo controlado por design**: a construção do pool é paga DENTRO do mesmo orçamento de 3s, não
antes dele — instâncias com poucos restarts (`kro124p`, `prob.100`, `rbg048a/050c/109a`, todas as
"muito grandes") simplesmente nunca constroem mais que 0-1 âncora extra (confirmado nos logs:
`restarts=0, ancoras=0` na maioria das seeds dessas instâncias), então o comportamento é
IDÊNTICO ao `v10` nelas (confirmado: `melhora_vs_v10_pct=0.000000` exato em `kro124p.1/2`,
`prob.100`, `rbg048a/050c/109a`). Instâncias pequenas/médias com dezenas de restarts em 3s
(`p43.2`/`p43.3`, `ESC07`/`ESC12`/`br17.10/12`) constroem o pool completo (3 âncoras extras) cedo e
se beneficiam da diversidade pelo resto do orçamento. Reaproveita 100% de primitivas já
verificadas (`double_bridge_v2`, `_otimizar_ate_convergir_v3`) — nenhuma checagem de precedência
nova, só uma política de qual ponto usar em cada restart.

### 35.3 Validação (330 execuções, 10 seeds × 33 instâncias, 0 violações, 0 diff_fo)

| Métrica | `v8` | `v10` | `v11` |
|---|---|---|---|
| Gap médio (headline) | +6,59% | +4,95% | **+4,03%** |
| Gap mediano | +3,61% | +1,51% | +1,86% |
| `p43.2` gap% (taxa bacia boa) | 65,88% (30%) | 37,83% (60%) | **37,74% (60%)** |
| `p43.3` gap% (taxa bacia boa) | 9,45% (90%) | 46,43% (50%) | **18,76% (80%)** |
| `p43.2`+`p43.3` combinado | 75,33 | 84,26 | **56,50** |

`v11` bate `v8` E `v10` no gap médio, e o combinado das 2 bimodais fica melhor que o PRÓPRIO `v8`
— confirma a hipótese: diversificar a origem do restart recupera a maior parte de `p43.3` SEM
sacrificar o ganho de `p43.2` que o `v10` tinha conquistado. Não é mais uma troca, é um ganho
genuíno nas duas.

**Comparação pareada (330 execuções, mesmas seeds):**

| vs. | Diferença mediana | Wilcoxon | Diferença média |
|---|---|---|---|
| `v10` | 0,00 (190/330 idênticas) | p=0,32 | −205,84/execução |
| `v8` | −8,00 | p=8,29×10⁻¹⁴ | −324,11/execução |

Mesmo padrão de leitura já usado pra adotar o `v8` (Seção 33.3): mediana pareada nula + Wilcoxon
não significativo contra `v10` = não muda o comportamento típico, é um efeito concentrado (quase
todo em `p43.3`) mas real, não compensado por perda equivalente em outro lugar (13 instâncias
melhoram, 9 empatam exatamente, só 3 pioram e por <0,5pp cada: `br17.12`, `ft53.3`, `ft70.3`).

Tabela de otimalidade (Seção 4.2-sexies) atualizada de novo: as 6 instâncias com ótimo
(quase-)provado agora batem o ótimo EXATO no melhor-de-10 (`p43.4` fecha também, achando 66.848
numa seed).

### 35.4 Decisão e estado ao final desta rodada

**Adotado `v11` como resultado oficial da Frente 2.** Arquivos oficiais:
`rerun_v11_10seeds_FULL.csv`, `variancia_10seeds_33_instancias_v11_RESUMO.csv`,
`frente2_estratificada_v11_10seeds.csv`. Detalhe completo:
`resultados_consolidados_heuristica.md` Seção 4.5-sexies (referência oficial). Tarefa #93
concluída.

**Excluindo as 2 bimodais residuais (`p43.2`/`p43.3`, n=31): gap médio +2,47%, mediano +1,51%** —
a leitura mais favorável de toda a rodada, mas **a meta do Carlos ("empatar com o PCGLNS") segue
NÃO atingida**, mesmo no recorte mais favorável possível.

Itens que continuam em aberto: `p43.2`/`p43.3` ainda não chegam a ≥90% de taxa de bacia boa (o
patamar que `p43.3` tinha sob `v8`) — aumentar `POOL_SIZE` além de 4, ou usar âncoras construídas
com um kick mais forte/mais fraco, são variações não testadas ainda; Tarefa #88 (`ESC47`, melhorou
muito como efeito colateral do Or-opt de bloco mas nunca foi formalmente diagnosticada); Or-opt de
bloco tamanho 3; 3-opt restrito nas instâncias de baixa densidade-Π (`kro124p.1/2/3`) que ainda têm
gap de dois dígitos mesmo após todos os mecanismos desta rodada.

## 36. Or-opt de bloco tamanho 3 — ganho amplo e significativo por execução (Tarefa #94, 07/08/2026)

Pedido direto do Carlos: **"tirar os gaps pequenos, fazer o método ganhar no quadro geral"** —
mudança de foco explícita, das 2 instâncias bimodais extremas (`p43.2`/`p43.3`) para o grupo grande
de instâncias com gap pequeno-mas-não-zero.

### 36.1 Mudança

`or_opt_bloco_uma_rodada_v3` (Seção 34) já era genérica em `tamanho_bloco`, só nunca tinha sido
testada além de k=2. Verificada k=3 contra a mesma referência exaustiva de força bruta
(`verificar_or_opt_bloco_k3.py`, mesma estratégia de varredura completa sem `break` cedo já
validada pra k=2): **0/16 divergências** — a prova de correção da janela (união de
predecessores/sucessores de todos os membros do bloco) generaliza sem nenhum ajuste.
`ils_perturbacao_v12.py` soma esse operador (4 no total: Or-opt 1, bloco-2, bloco-3, 2-opt) na
reotimização pós-perturbação, mantendo intacta a arquitetura do `v10`/`v11` (descida inicial e
âncoras do pool do `v11` continuam usando o otimizador SEM bloco).

### 36.2 Spot-check antes de comprometer com validação completa

10 seeds em 11 instâncias representativas do "gap pequeno" (`ft53.1-3`, `ft70.1-3`, `ESC47`,
`prob.42`, `rbg048a`, `rbg109a`) e das historicamente difíceis (`p43.2`, `p43.3`, `kro124p.1/2/3`,
`prob.100`) antes de rodar a validação cara de 330 execuções. Sinal forte e consistente: 8/10
instâncias do primeiro grupo melhoram (`ft70.2` −277/execução, `ESC47` −92,6/execução, `ft70.1`
−172,7/execução), e as instâncias antes difíceis também melhoram bastante (`kro124p.2` −1.372,9,
`p43.2` −2.176,9, `kro124p.1` −437,1) — só `kro124p.3` piora um pouco (+210,8). Sinal forte o
bastante pra justificar a validação completa.

### 36.3 Validação completa (330 execuções, 10 seeds × 33 instâncias, 0 violações, 0 diff_fo)

| Métrica agregada | `v8` | `v10` | `v11` | `v12` |
|---|---|---|---|---|
| Gap médio | +6,59% | +4,95% | +4,03% | **+3,34%** |
| Gap mediano | +3,61% | +1,51% | +1,86% | **+0,52%** |
| Vitórias/empates | 3 | 6 | 5 | **8** |
| Faixa "pequenas" | +0,93% | +0,35% | +0,47% | **+0,00%** |
| Faixa "muito grandes" | +11,21% | +7,60% | +7,44% | **+5,41%** |

21/33 instâncias melhoram vs. `v11`, 5 empatam exatamente, só 7 pioram (e só `prob.42` por mais de
0,3pp). `ESC47` (+26,09% sob `v8`) e `prob.100` (+10,49% sob `v8`) passam a **bater o PCGLNS**.
`br17.12` acerta o ótimo em toda seed. `p43.2`/`p43.3` mantêm exatamente a mesma taxa de bacia boa
do `v11` (60%/80%) — confirma que o operador extra não interfere na dinâmica de escape.

**Comparação pareada (330 execuções, mesmas seeds) — a primeira desta rodada com efeito
DETECTÁVEL a nível de execução individual, não só agregado:**

| vs. | Diferença mediana | Wilcoxon | Diferença média |
|---|---|---|---|
| `v11` | 0,00 (74/330 idênticas) | **p=4,73×10⁻⁴** | −97,49/execução |
| `v8` | −11,00 | p=3,41×10⁻¹⁵ | −421,60/execução |

Todas as adoções anteriores desta rodada (`v8`, `v10`, `v11`) tinham mediana pareada nula e
Wilcoxon NÃO significativo contra a versão anterior imediata — efeito real mas concentrado em 1-2
instâncias de alta variância. `v12` é diferente: 158 execuções estritamente melhores contra 98
piores é um padrão distribuído, não um outlier disfarçado de agregado.

### 36.4 Decisão e estado ao final desta rodada

**Adotado `v12` como resultado oficial da Frente 2.** Arquivos oficiais:
`rerun_v12_10seeds_FULL.csv`, `variancia_10seeds_33_instancias_v12_RESUMO.csv`,
`frente2_estratificada_v12_10seeds.csv`. Detalhe completo:
`resultados_consolidados_heuristica.md` Seção 4.5-septies. Tarefa #94 concluída.

**Excluindo `p43.2`/`p43.3` (n=31): gap médio +1,74%, mediano +0,39%** — mediana abaixo de meio
ponto percentual pela primeira vez, muito perto da paridade que o Carlos pediu nesse recorte. A
meta geral ("empatar com o PCGLNS", 33 instâncias) segue não atingida, mas o efeito size
rank-biserial caiu de +1,00 (início da sessão, 0 vitórias) para +0,74 (agora, 25/33 vitórias
diretas de 33) — o quadro geral mudou de qualitativamente unilateral pra genuinamente competitivo.

`ESC47`/`prob.100` batendo o PCGLNS supera na prática a necessidade da Tarefa #88 original (embora
a causa raiz teórica do gap anterior de `ESC47` nunca tenha sido isolada formalmente — só
contornada pelo ganho de poder de busca).

Itens em aberto pra próxima rodada: `p43.2`/`p43.3` continuam sendo o maior bloco de gap
concentrado (nenhuma chega a ≥90% de bacia boa); investigar a regressão isolada de `prob.42`;
3-opt restrito em `kro124p.1/2/3` (ainda com gap de dois dígitos, o maior bloco de gap não-bimodal
restante).

**07/08/2026 — continuação imediata: Or-opt de bloco tamanho 4 (`ils_perturbacao_v13.py`) →
TESTADO E REJEITADO, não substitui `v12`:** hipótese natural (já que k=2→3 ajudou, k=3→4 ajudaria
mais) testada e refutada. Verificação de correção passou (0/15 divergências,
`verificar_or_opt_bloco_k4.py`), mas o spot-check (3 seeds em 10 instâncias, depois 10 seeds nas 4
mais suspeitas) mostrou regressão consistente e não-ruidosa: `kro124p.1` +354,6/execução,
`kro124p.3` +693,1/execução, `ft70.2` +217,5/execução — pior que `v12` nas 3, de forma repetida
(não só 1 seed ruim). Diagnóstico provável: somar um 5º operador ao ciclo de convergência aumenta o
custo por iteração, reduzindo quantas tentativas de perturbação cabem no orçamento fixo de 3s —
pras instâncias grandes/de poucos restarts (`kro124p`), esse é exatamente o recurso mais escasso, e
perdê-lo pesa mais que o ganho do movimento extra. `p43.3` também mostrou instabilidade extra (uma
seed antes na bacia boa sob `v12` caiu na bacia ruim sob `v13`, taxa agregada igual mas com menos
sinal de robustez). **Não promovido a validação completa nem adotado** — o ganho de tamanho de
bloco satura (e reverte) entre k=3 e k=4, ao contrário do que a extrapolação ingênua sugeria.
Mantido como registro de mecanismo tentado e descartado (mesmo padrão do `v7`), não um erro de
implementação. `v12` continua sendo o resultado oficial da Frente 2.

**07/08/2026 — continuação: ataque direto a p43.2/p43.3 (Carlos: "vamos até o fim") — explorado,
sem substituto claro pro `v12`:**

Diagnóstico primeiro (nunca feito a fundo antes, item deixado em aberto desde a Seção 33):
densidade de precedência de cada `p43.x` (pares-Π / grupos) — `p43.1`=0,256, `p43.2`=0,791,
`p43.3`=2,233, `p43.4`=11,535. Progressão clara: quanto mais denso, mais fácil (`p43.4` nunca
precisou de mecanismo nenhum, `p43.1` nunca foi bimodal). `p43.2` tem MENOS restrição que `p43.3` —
espaço de ordens válidas maior, mais "lugar pra se perder" numa perturbação aleatória. Consistente
com a Tarefa #92 (densidade baixa = espaço de busca grande = difícil), mas comparando com `ESC47`
(densidade 0,667, entre `p43.2` e `p43.3`) e `kro124p.3` (densidade 2,660, tão densa quanto `p43.3`
mas ainda com gap de dois dígitos) fica claro que densidade sozinha não prediz dificuldade —
tamanho absoluto do componente também importa, e provavelmente a estrutura dos pares (cadeias
longas vs. pares dispersos), não só a contagem.

Testado (`v14`/`v15`/`v16`, não promovidos a validação completa):
- `v14`: só reduzir `FALHAS_PARA_RESTART` (40→10-15) pra fazer `p43.2`/`p43.3` restartarem mais
  vezes (achado: com 40, `p43.2` restarta só ~1,7×/execução em média — nem chega a encher o pool
  de 4 âncoras). Resultado: mais restarts confirmados, mas taxa de bacia boa **não muda** — a
  frequência sozinha não é o gargalo.
- `v15`: `FALHAS_PARA_RESTART=15` + força de kick ESCALONADA por índice de âncora (âncora 1: 2-5
  double-bridges, âncora 2: 6-9, âncora 3: 10-13, em vez de sempre 2-5). Resultado real e grande em
  `p43.2` (60%→80% bacia boa, gap 37,5%→19,0%), mas com 2 custos: `p43.3` piora (80%→70% bacia boa,
  gap 18,7%→28,0%) e as instâncias grandes/pouco-densas (`kro124p.1/2/3`, que dependiam do
  `FALHAS_PARA_RESTART=40` pra ter tempo de refino contínuo — o mesmo efeito colateral já
  documentado na calibração original do `v8`, Seção 33.2) regridem ~1-2pp cada; `ESC47` perde o
  status de "bate o PCGLNS" (volta a ficar ~2,7% atrás). Estimativa grosseira do efeito líquido
  somando as mudanças em pp dessas 7 instâncias: praticamente zero (o ganho de `p43.2` é quase
  todo cancelado pelas perdas em `p43.3`+`ESC47`+`kro124p.1/2/3` juntas) — não é um `v12`→melhor
  claro, é uma REDISTRIBUIÇÃO do gap entre instâncias diferentes.
- `v16`: isola a variável — mantém `FALHAS_PARA_RESTART=40` (não perturba as instâncias grandes) e
  testa só o kick escalonado. Resultado: como `p43.2` raramente chega ao 2º/3º índice do pool nessa
  cadência, o ganho de `v15` desaparece quase todo (`p43.2` volta a ~60% bacia boa, igual ao `v12`)
  — confirma que o ganho do `v15` dependia da COMBINAÇÃO restart-mais-frequente + kick-mais-forte,
  não de nenhum dos dois isoladamente.

**Conclusão desta sub-investigação**: não há, nesta rodada, um ajuste de parâmetro GLOBAL simples
que melhore `p43.2` sem custar em outro lugar. Um esquema verdadeiramente adaptativo por tamanho/
densidade de componente poderia, em princípio, dar o melhor dos dois mundos, mas exigiria um
critério de adaptação principiado (não hard-code por nome de instância — risco real de
overfitting ao conjunto de teste) e uma nova rodada de verificação; não implementado nesta sessão
por relação esforço/retorno decrescente já demonstrada nos últimos 2 experimentos (`v13`, `v15`).
`v12` continua sendo o resultado oficial da Frente 2. `p43.2`/`p43.3` permanecem um problema
genuinamente em aberto — agora melhor DIAGNOSTICADO (densidade + tamanho, não só "bimodal e
pronto"), mas sem solução limpa encontrada.

## 37. Mecanismo adaptativo por componente — detecção de bimodalidade em tempo de execução (Tarefas #97/#98, 07/08/2026)

Carlos, diante do resultado da Seção 36 (nenhum ajuste global limpo), escolheu explicitamente
entre 3 caminhos oferecidos ("encerrar e ir para escrita", "tentar mecanismo adaptativo por
componente", "atacar `kro124p.1/2/3` especificamente"): **"tentar o mecanismo adaptativo por
componente"** — não um parâmetro global fixo, um critério que decide em tempo real, por
componente, sem hard-code de nome/tamanho/densidade de instância.

### 37.1 v17: trocar contagem por tempo — mesma tensão, unidade não era o problema

Hipótese inicial: `FALHAS_PARA_RESTART` é uma CONTAGEM, mas o custo por tentativa varia muito
entre componentes (uma tentativa em `p43.2`, 43 grupos, custa ~0,04s; em `kro124p`, 100 grupos,
custa bem mais) — talvez o mesmo valor de contagem signifique coisas muito diferentes em
orçamento real gasto. `ils_perturbacao_v17.py` troca a unidade do gatilho de restart de "N falhas
consecutivas" para "T segundos sem melhora" (checado após cada tentativa completa). Testado
T=0,20/0,30 em `p43.2`/`p43.3`/`kro124p.1`/`kro124p.3`/`ESC47`: **mesma tensão fundamental**
(mais restart ajuda as bimodais, custa as grandes/densas) reaparece idêntica trocando a unidade —
confirma que o problema não é descompasso de unidade, é que `kro124p`/`ESC47` genuinamente não se
beneficiam de mais diversificação e `p43.2` genuinamente se beneficia muito, e qualquer ritmo fixo
(contagem OU tempo) que sirva bem a um dos dois lados serve mal ao outro.

### 37.2 v18: sondagem-depois-decide, limiar de espalhamento — resultado misto, REJEITADO

Mudança de fato adaptativa: em vez de assumir a priori quem precisa de mais restart, **medir em
tempo real**. Constrói o pool de âncoras como sempre (kick escalonado por índice, do `v11`), mas
inicia cada componente com um limiar de restart de SONDAGEM baixo (`FALHAS_PARA_RESTART_SONDA=15`)
só pra juntar dados rápido. A cada restart, registra a qualidade (`fo_trabalho`) alcançada
naquele ciclo. Após `N_SONDAGENS=2` pontos, decide: se o espalhamento `(máx−mín)/mín` entre os 2
pontos for `≥ LIMIAR_BIMODAL=0,25` (25%), mantém o limiar agressivo (`FALHAS_PARA_RESTART_BIMODAL
=12`, modo bimodal) pelo resto do orçamento; senão, sobe pro limiar padrão conservador
(`FALHAS_PARA_RESTART_PADRAO=40`), protegendo o tempo de refino contínuo de quem não precisa de
diversificação.

**Duas iterações internas de calibração** antes de validar: (1) o sinal de detecção original
(espalhamento entre as ÂNCORAS do pool, construídas com o otimizador fraco) nunca disparava pra
`p43.2` — trocado pro espalhamento entre os `resultados_por_ciclo` (a qualidade real alcançada
por ciclo de perturbação+reotimização forte, que de fato reflete a bacia em que a busca está).
(2) com `N_SONDAGENS=3`/`LIMIAR_BIMODAL=0,08` a sondagem obrigatória custava tempo real até em
componentes NÃO-bimodais que raramente completam os 3 ciclos dentro dos 3s (`ESC47` e vizinhos
ficavam "presos" na cadência agressiva quase o orçamento inteiro, sem nunca chegar a reverter) —
corrigido subindo o limiar pra 0,25 (elimina falso-positivo de DETECÇÃO) e reduzindo `N_SONDAGENS`
pra 2 (decisão mais rápida, menos tempo preso na sondagem).

**Validação completa (330 execuções, 10 seeds × 33 instâncias): 0 violações, 0 diff_fo.**

| Métrica agregada (vs. PCGLNS) | `v12` | `v18` |
|---|---|---|
| Gap médio | +3,34% | **+3,20%** |
| Gap mediano | **+0,52%** | +0,94% |
| Vitórias/empates | 8 | **9** |
| `p43.2` (gap / bacia boa) | 37,51% / 60% | **18,93% / 80%** |
| `p43.3` (gap / bacia boa) | **18,69% / 80%** | 27,98% / 70% |

`p43.2` melhora dramaticamente (razão: a sondagem consegue juntar os 2 pontos rápido nessa
instância barata, detecta a bimodalidade de verdade e mantém o modo agressivo). Mas **`p43.3`
REGRIDE** (a segunda bimodal, protegida desde o `v11`, volta a piorar) e a comparação pareada
(330 execuções, mesmas seeds) contra `v12` é **estatisticamente significativa e DESFAVORÁVEL**:
Wilcoxon p=6,12×10⁻⁴, 130 execuções piores contra 93 melhores (mediana da diferença ainda 0, mas
o sinal de maioria é claramente contra). Diagnóstico direto (per-seed, `kro124p.2/3/4`): a
sondagem SEMPRE paga o custo de 2 restarts no limiar agressivo antes de decidir — isso só é de
fato grátis pra componentes que NUNCA restartam dentro do orçamento (`kro124p.1`, `ESC07/12`,
`br17.10/12`, confirmado com `restarts=0` idêntico ao `v12` em toda seed). Componentes que
restartam ocasionalmente SEM serem bimodais (`kro124p.2/3/4`) pagam o imposto da sondagem sem
nunca receber o benefício compensador — `kro124p.4` sozinho perde 2,72%. **Não adotado**: viola o
critério do projeto (maioria não pode piorar + sinal de execução não pode ser desfavorável) apesar
do agregado (média) melhorar.

### 37.3 v19: subir o limiar de sondagem de 15 para 25 — ADOTADO

Diagnóstico do `v18` sugere o ajuste direto: se o custo é "pagar 2 restarts no limiar de sondagem
antes da decisão", subir esse limiar (mais perto do padrão 40) reduz o imposto pra quem não
precisa, desde que `p43.2` (tentativas baratas, ~0,04s cada) ainda consiga juntar os 2 pontos
dentro dos 3s de orçamento. `ils_perturbacao_v19.py`: idêntico ao `v18`, só
`FALHAS_PARA_RESTART_SONDA` sobe de 15 para 25.

Spot-check dirigido (10 seeds, `kro124p.2/3/4` + `p43.2/3`) confirmou a hipótese antes de
comprometer com a validação completa: `kro124p.2` volta a `restarts=0` em quase toda seed (FO
praticamente idêntica ao `v12`, diferenças residuais são só ruído de relógio, não mais
mecanismo); `kro124p.3` recupera por completo (chega a ganhar um pouco); `p43.3` empata com `v12`
(18,68% vs. 18,69%); `p43.2` mantém mais da metade do ganho do `v18` (28,29% de gap, vs. 37,51%
do `v12` e 18,93% do `v18`).

**Validação completa (330 execuções, 10 seeds × 33 instâncias): 0 violações, 0 diff_fo.**

| Métrica agregada (vs. PCGLNS) | `v8` | `v10` | `v11` | `v12` | `v18` (rejeitado) | `v19` |
|---|---|---|---|---|---|---|
| Gap médio | +6,59% | +4,95% | +4,03% | +3,34% | +3,20% | **+3,04%** |
| Gap mediano | +3,61% | +1,51% | +1,86% | +0,52% | +0,94% | 0,69% |
| Vitórias/empates | 3 | 6 | 5 | 8 | 9 | **9*** |
| Instâncias ≥ `v12` | — | — | — | — | 16/33 | **23/33** |
| `p43.2` (gap / bacia boa) | — | 37,83% | 37,74% | 37,51% / 60% | 18,93% / 80% | **28,29% / 70%** |
| `p43.3` (gap / bacia boa) | — | 46,43% | 18,76% | 18,69% / 80% | 27,98% / 70% | **18,68% / 80%** |

\* conjunto de instâncias diferente do `v12` — ganha `ESC63` (agora acerta o ótimo em toda seed),
perde `ESC47` (ver ressalva abaixo).

**Comparação pareada (330 execuções, mesmas seeds) — o critério decisivo:**

| vs. | Diferença mediana | Wilcoxon | Diferença média | Leitura |
|---|---|---|---|---|
| `v12` | 0,00 (130/330 idênticas) | **p=0,53 (NÃO significativo)** | −41,0/execução | mesmo padrão "efeito concentrado e real" do `v8`/`v11` |
| `v18` | 0,00 | p=1,10×10⁻³ | −66,1/execução | `v19` bate `v18` também |
| `v8` | −19,0 | p=4,06×10⁻²⁰ | −462,6/execução | |

Diferente do `v18`, a comparação `v19` vs. `v12` **não é estatisticamente significativa**
(101 execuções melhores vs. 99 piores vs. 130 empates) — não muda o comportamento típico, é um
efeito real mas concentrado nas instâncias-alvo, o mesmo padrão já usado para justificar `v8` e
`v11`. 23/33 instâncias empatam ou melhoram (só 10 pioram, e a maioria por <0,5pp) — bem mais
saudável que os 16/33 do `v18`.

**Ressalva honesta, específica e nova:** duas instâncias pagam custo real que não aparecia no
`v18`: `kro124p.4` (−1,64%, cerca de 40% do custo do `v18` recuperado, não 100%) e **`ESC47`
(−3,46%, perde o status de "bate o PCGLNS" que tinha desde o `v12`)** — a mudança de limiar
resolveu o problema estrutural do `kro124p.2/3` quase por completo mas não elimina por completo o
imposto de sondagem em componentes que restartam com frequência moderada mesmo sob `v12`
(`kro124p.4` sempre restartou 0-2× mesmo sob `v12`; `ESC47` também). Ao nível de TIER
(`frente2_estratificada_v19_10seeds.csv`), o efeito líquido é neutro-a-positivo mesmo assim: tier
"muito grandes" fica EXATAMENTE igual ao `v12` (5,41%→5,41%, `kro124p.3` compensa `kro124p.4`),
tier "grandes" melhora (2,06%→1,76%, outras instâncias do grupo de `ESC47` compensam).

### 37.4 Decisão e estado ao final desta rodada

**Adotado `v19` como resultado oficial da Frente 2**, primeira versão desta sub-família
(`v14`-`v19`, 6 tentativas) a satisfazer os 4 critérios do projeto simultaneamente: agregado
melhora (média E não só concentrado), maioria das instâncias não piora (23/33), comparação
pareada não-significativa/favorável a nível de execução (ao contrário do `v18`), 0 violações.
Arquivos oficiais: `rerun_v19_10seeds_FULL.csv`, `variancia_10seeds_33_instancias_v19_RESUMO.csv`,
`frente2_estratificada_v19_10seeds.csv`, `ils_perturbacao_v19.py`. Detalhe completo:
`resultados_consolidados_heuristica.md` Seção 4.5-octies. Tarefas #97/#98 concluídas.

**Excluindo `p43.2`/`p43.3` (n=31): gap médio +1,72%, mediano +0,47%** — praticamente igual ao
recorte do `v12` (+1,74%/+0,39%), confirmando que o ganho do `v19` está concentrado nas 2
bimodais sem degradar sensivelmente o resto do conjunto.

Itens em aberto pra próxima rodada, agora mais estreitos: `kro124p.4` e `ESC47` pagam um custo
residual específico e diagnosticado (imposto de sondagem em componentes de restart ocasional
não-bimodal) que subir o limiar reduziu mas não eliminou — um critério de "só ativa a sondagem se
o componente já demonstrou capacidade de completar vários ciclos rápido" poderia, em princípio,
proteger esses casos também, mas não foi tentado (relação esforço/retorno decrescente após 6
iterações desta família de mecanismo); `kro124p.1/2/3` continuam com gap de dois dígitos apesar de
toda a melhoria (agora majoritariamente por tamanho/custo-por-avaliação, não mais por parâmetro de
restart mal calibrado); nem `p43.2` (70%) nem `p43.3` (80%) chegam a ≥90% de taxa de bacia boa.

**07/08/2026 — continuação imediata (Carlos: "continua tentando atacar as instâncias no geral") —
2 tentativas de corrigir a ressalva do `v19` (`kro124p.4`/`ESC47`), ambas via spot-check,
NENHUMA promovida a validação completa:**

- **`v20` — inverter a ordem (seguro-primeiro, acelera só se sobrar tempo no 1º restart):** em vez
  de sondar primeiro e decidir depois (`v18`/`v19`), começa no limiar seguro (40, igual ao `v12`) e
  só liga o modo sondagem se, quando a 1ª leva de 40 falhas consecutivas termina, sobrou ≥50% do
  orçamento (evidência de componente barato). Spot-check (10 seeds): protege `ESC47`
  quase por completo (−3,46%→**+0,90%**, várias seeds idênticas ao `v12`) e reduz bastante o custo
  de `kro124p.4` (−1,64%→**−0,57%**) — a hipótese de proteção estava certa. **Mas quebra `p43.2`**:
  o gatilho nunca disparou em NENHUMA das 10 seeds (`bimodal=0` sempre) — acumular 40 falhas
  CONSECUTIVAS depende também da taxa de aceitação (que ainda é alta no início da busca, mesmo em
  componente barato), não só do custo por tentativa, então o sinal "sobrou tempo quando a leva de
  40 terminou" não separa `p43.2` do grupo caro. `p43.2` volta exatamente aos 60% de bacia boa do
  `v12` original — perde 100% do ganho conquistado desde o `v18`. **Não promovido.**
- **`v21` — trocar o sinal de gate por checkpoint de relógio fixo:** em vez de esperar a 1ª leva de
  40 falhas terminar, checa 1 única vez, num instante fixo (0,5s desde o início da componente),
  quantas TENTATIVAS brutas de perturbação (não falhas consecutivas — tentativas, aceitas ou não)
  já foram completadas; se ≥15, liga sondagem a partir dali, senão trava no limiar seguro. Corrige
  o `v20`: `p43.2` volta a disparar a detecção (4/10 seeds) e recupera quase todo o gap do `v18`
  (28,29%→**18,8%**, 80% de bacia boa, empatando com o melhor resultado da sessão). Só que
  **`p43.3` piora mais que em qualquer versão anterior** (80%→**60%** de bacia boa, gap
  18,68%→**37,0%**, pior até que o `v18`) — o timing exato de quando a sondagem liga (0,5s fixo em
  vez de "a partir do 1º restart") muda o padrão de consumo do RNG cedo o bastante pra alterar em
  qual bacia `p43.3` cai, sem uma história causal clara (mesmo tipo de sensibilidade caótica a
  detalhes de implementação já visto na comparação `v18` vs. `v19` do `ESC47`). **Não promovido.**

**Conclusão desta sub-rodada**: 8 tentativas ao todo na família de mecanismo adaptativo
(`v14`-`v21`). Cada ajuste que protege melhor um lado (`kro124p`/`ESC47`) parece custar o outro
lado (`p43.2` ou `p43.3`) de forma não previsível a priori — sinal de que o espaço de busca ao
redor dessas 2 bimodais é sensível a detalhes finos de timing/ordem de exploração, não só ao
parâmetro "quão agressivo". `v19` continua sendo o resultado oficial (nenhuma tentativa posterior
supera seu equilíbrio geral sem introduzir uma regressão nova e pelo menos tão grande). Detalhe:
`ils_perturbacao_v20.py`/`v21.py` mantidos como registro (spot-check apenas, não validados nas 33
instâncias — a falha ficou clara antes de justificar o custo da validação completa).

## 38. Or-opt de bloco invertido — operador novo (não mais ajuste de restart), verificado, testado em 2 posições de integração, nenhuma adotada (Tarefa #99, 07/08/2026)

Carlos: "pode testar mais maneiras de otimização" — mudança de eixo: em vez de mais uma variação
do mecanismo de restart (esgotado após 8 tentativas, Seção 37), um OPERADOR novo. `kro124p.1/2/3`
nunca foram atacados por um operador — só por ajuste de quando/quanto restartar.

### 38.1 Desenho e prova de correção

`or_opt_bloco_invertido_uma_rodada_v3` (`busca_local_v4.py`): extensão do Or-opt de bloco já
verificado (Seção 36) — além de relocar o bloco mantendo sua ordem interna, também tenta relocá-lo
INVERTIDO quando seguro. É um movimento não alcançável por 2-opt (reverte mas não desloca) nem por
Or-opt de bloco comum (desloca mas não reverte) — o análogo, no espaço de grupos, a um caso
restrito de 3-opt. A janela de inserção `[L,R]` é idêntica à do bloco comum (só depende de QUAIS
grupos estão no bloco, não da ordem interna) — mas a orientação invertida só é segura quando o
bloco não contém nenhum par-Π interno (senão inverteria a ordem relativa desse par, violação);
checado explicitamente antes de habilitar a orientação invertida por bloco candidato.

### 38.2 Bug crítico encontrado e corrigido EM AUTOVERIFICAÇÃO (antes de qualquer promoção)

1ª versão computava o delta de custo da orientação invertida usando só as 2 arestas de fronteira,
assumindo implicitamente que o custo INTERNO do bloco (arestas entre seus membros) é o mesmo nas
duas orientações — válido só se a matriz de distância for simétrica. **A matriz do PCGTSPLIB usada
aqui é ASSIMÉTRICA** (`dist(5,7)=423` vs. `dist(7,5)=1072` na `ESC07`, confirmado por
instrumentação ao vivo). Sintoma: a função entrava em CICLO INFINITO — aplicava uma "melhoria" de
−488 que na verdade PIORAVA o tour real em +161 (aplicar-e-desaplicar o mesmo par de movimentos
parecia sempre compensador). Fix: o custo interno do bloco é recomputado explicitamente nas duas
direções e a diferença soma-se ao delta de fronteira — mesmo princípio já usado (corretamente,
desde sempre) pelo 2-opt v3, que nunca assumiu invariância de segmento revertido. A referência de
verificação (gerar-e-testar) tinha o MESMO tipo de atalho e también foi corrigida (senão a
verificação seria cega ao próprio bug). Um 2º problema, menor, também apareceu e foi corrigido:
diferença de ORDEM de varredura (candidatos forward-depois-invertido vs. intercalados por posição)
causava desempate diferente em deltas empatados, gerando 3/28 divergências espúrias — corrigido
igualando a ordem de varredura entre versão rápida e referência (mesmo cuidado já documentado na
Seção 36, "não confundir diferença de estratégia com bug de corretude").

**Verificação final: 0/32 divergências, 0 violações** (16 instâncias × k∈{2,3}, incluindo
`kro124p.1`/`ft70.1`, as maiores do conjunto). `verificar_or_opt_bloco_invertido.py`.

### 38.3 Duas tentativas de integração no ILS, nenhuma adotada

- **`v22` (substituir o Or-opt de bloco comum pelo invertido em TODO ciclo de reotimização
  pós-perturbação)**: mesma contagem de operadores do `v19` (4), só cada passada de bloco fica mais
  cara (testa 2 orientações por posição). Spot-check (5 seeds): repete o MESMO padrão já visto no
  `v13` (bloco tamanho 4, Seção 36) — operador mais rico mas mais lento reduz quantas tentativas de
  perturbação cabem no orçamento de 3s. `kro124p.1` piora ~1% (36761→37123), `kro124p.2` ~0,5%
  (37492→37673). **Achado novo, não visto no `v13`**: também prejudica a detecção de bimodalidade
  do `v19` — `p43.2` caiu de 5/5 pra 2/5 seeds na bacia boa (menos throughput = a sondagem tem
  menos chance de juntar os 2 pontos de dados rápido). **Não promovido.**
- **`v23` (polimento final, 1x por componente)**: em vez de pagar o operador mais forte em toda
  tentativa (rouba throughput do laço principal), reserva 10% do orçamento do componente pro fim e
  aplica o otimizador com bloco invertido só' UMA VEZ, sobre a MELHOR solução já encontrada — o
  laço principal (do qual `kro124p` e a detecção de bimodalidade dependem) fica praticamente
  intocado. Spot-check (5 seeds, 8 instâncias): `p43.2` volta a 4-5/5 bacia boa (mecanismo
  preservado, diff média +0,02%), `p43.3` EXATAMENTE igual ao `v19` em todas as 5 seeds (+0,00%),
  `kro124p.1` neutro (−0,06%), `ESC47` levemente melhor (−0,24%) — mas `kro124p.2/3/4` e
  `prob.100` mostram um custo residual pequeno e consistente (+0,32% a +0,46% cada, do próprio
  corte de 10% do orçamento principal). **Sem ganho líquido claro** — o polimento final custa mais
  do que rende nesta amostra pequena. **Não promovido, não validado nas 33 completas** (sinal
  insuficientemente positivo pra justificar o custo).

### 38.4 Estado ao final

`v19` continua o resultado oficial. O operador em si (`or_opt_bloco_invertido_uma_rodada_v3`) é uma
contribuição verificada e correta, mantida no código (`busca_local_v4.py`) para uso futuro, mas
NENHUMA das 2 posições de integração testadas rendeu ganho líquido claro nesta rodada —
`kro124p.1/2/3` continuam com gap de dois dígitos. Hipótese não testada: talvez o operador precise
de um orçamento de tempo maior (fora da comparação justa de 3s) pra compensar seu custo, ou um
ponto de integração ainda mais seletivo (ex. só nas primeiras N tentativas de cada componente, ou
só em componentes acima de certo tamanho) — não tentado por relação esforço/retorno decrescente
após 2 tentativas de integração + a rodada inteira de mecanismo de restart (`v14`-`v21`) já
esgotada. Achado colateral de valor permanente: confirma, pela 2ª vez nesta sessão (a 1ª foi o
`v13`), que operadores de busca local mais ricos-mas-mais-lentos tendem a PERDER pro throughput de
tentativas dentro do orçamento fixo de 3s nesta arquitetura — um padrão agora bem estabelecido, não
mais um achado isolado.

## 39. Engenharia de performance — `array.array` na matriz de distâncias, ganho medido mas neutro em escala (Tarefa #100, 07/08/2026)

Carlos: "outro ângulo, não relacionado a busca local" — depois de esgotar a família de mecanismo de
restart (8 versões, Seção 37) e as 2 posições de integração do operador novo (Seção 38), mudança
explícita de eixo: não mais desenho de algoritmo/operador, e sim engenharia de performance da
implementação — a mesma lógica, mais rápida, deixaria caber mais tentativas de perturbação no
orçamento fixo de 3s.

### 39.1 Profiling e hipótese

`cProfile` em `resolver_com_ils_v19` sobre `kro124p.1` (a instância mais lenta/maior, 514 cidades):
`_dist` é chamada 8.296.635 vezes num único run de 3s, consumindo 1,08s de tottime (~34% do
runtime total) — hotspot dominante, muito à frente do 2º colocado (`or_opt_uma_rodada_v3`, 1,14s de
cumtime mas só 48 chamadas). Hipótese: acelerar o lookup `matrix[a-1][b-1]` sem tocar em nenhum
comportamento do algoritmo aumentaria o throughput de tentativas, especialmente nas instâncias
grandes/lentas (`kro124p.1/2/3/4`) onde cabem hoje só ~40-120 tentativas em 3s.

### 39.2 Mudança e prova de equivalência ANTES de aplicar

Mudança escolhida (a mais conservadora entre várias testadas em microbenchmark isolado): trocar as
LINHAS da matriz de `list` pra `array.array('d', ...)`, mantendo `matrix[a-1][b-1]` idêntico em
`_dist` e em todos os ~15 call sites — zero mudança de assinatura, zero mudança de qualquer outro
arquivo. Confirmado via `Grep` que `matrix` é só-leitura em todo o código (nunca mutada, nenhum
método específico de `list` usado). **Equivalência comportamental verificada EXAUSTIVAMENTE antes
de aplicar**: `_dist(matrix_list, a, b) == _dist(matrix_array, a, b)` pra TODO par (a,b) válido, em
5 instâncias incluindo a maior (`kro124p.1`, n=514) — 0 divergências em ~630 mil pares testados.
Único arquivo alterado: `heuristica_direta_pcgtsp.py` (`parse_pcglns`, + `import array`).

### 39.3 Medição end-to-end: cuidado com o baseline de comparação

1ª tentativa de medição (comparar contra `rerun_v19_10seeds_FULL.csv`, gerado numa sessão anterior)
sugeriu efeito nulo ou até levemente negativo no throughput — resultado estranho dado o hotspot de
34%. Causa identificada: comparar contra um CSV de uma sessão DIFERENTE não é um teste controlado —
o sandbox compartilhado pode ter carga de sistema diferente entre sessões, e como o laço do ILS é
limitado por `time.time()`, qualquer contenção de CPU externa muda diretamente quantas tentativas
cabem, contaminando a comparação. Corrigido com um teste A/B controlado de verdade: MESMO processo,
mesma sessão, monkeypatch alternando `list`-rows vs. `array.array`-rows back-to-back, mesma
instância/seed, uma condição imediatamente após a outra. Resultado limpo: `kro124p.1` (6/6 seeds)
e `kro124p.4` (4/4 seeds) — `array.array` SEMPRE com throughput igual ou maior que `list`, nunca
menor (ex. `kro124p.1` seed 3: 38→42 tentativas). Confirma que o ganho é real, só pequeno (~5-10%
mais tentativas), e mascarado por ruído de sessão quando comparado contra um CSV antigo.

### 39.4 Validação completa (33 × 10 seeds) contra o baseline oficial `v19`

Mesmo assim, a pergunta que importa é se esse ganho pequeno de throughput se traduz em FO melhor em
escala. `rerun_v19_perf_chunk.py` (mesmo padrão resumível/incremental de sempre) rodou as 33
instâncias × 10 seeds com o código já otimizado, comparado par-a-par contra
`rerun_v19_10seeds_FULL.csv` (baseline oficial, código pré-otimização):

- **0 violações em ambos os lados** (330/330 pares).
- Diferença de FO: **média +0,0145%, mediana 0,00%** — estatisticamente indistinguível de zero.
- **294/330 (89%) pares EXATAMENTE empatados** em FO (mesmo ótimo local encontrado apesar da
  pequena diferença de tentativas).
- Nível de execução: 10 melhor / 26 pior / 294 empate — direção levemente desfavorável, mas
  dominada por ruído (diferenças de 1-3 tentativas em buscas estocásticas não mudam o resultado de
  forma sistemática).
- **Wilcoxon pareado: p=0,37 (não significativo)**.
- Throughput agregado (`perturb_tentadas` somado nas 330 execuções): -5,57% — na direção OPOSTA à
  esperada, confirmando que a comparação em escala completa contra o CSV antigo carrega o mesmo
  ruído de sessão identificado na Seção 39.3 (o teste A/B controlado continua sendo a evidência mais
  confiável do efeito real do código).

### 39.5 Decisão e conclusão honesta

Mudança MANTIDA no código (`heuristica_direta_pcgtsp.py`) — é comportamentalmente equivalente
(prova exaustiva), não piora nada em escala (0 violações, média/mediana ~0, Wilcoxon não
significativo), e tem ganho real ainda que pequeno em teste controlado. Mas o resultado honesto é
que **essa frente não move a agulha do objetivo "empatar com o PCGLNS"**: mesmo o ganho de ~5-10%
em tentativas nas instâncias mais lentas (`kro124p.1/2/3/4`, hoje ~40-120 tentativas em 3s) é
pequeno demais pra fazer diferença sistemática de FO quando o espaço de busca é tão maior que o
número de tentativas que cabem no orçamento — o gargalo ali não é a velocidade do lookup de
distância, é o TAMANHO combinatório do espaço de busca relativo ao orçamento fixo de 3s. Isso é
consistente com (e reforça) o padrão já estabelecido nas Seções 36-38: throughput de tentativas
importa mais que a riqueza/velocidade de cada tentativa individual nesta arquitetura, mas há um
piso — abaixo de uma certa margem de ganho de throughput, o efeito desaparece no ruído estocástico
da busca. `v19` permanece o resultado oficial (os números já publicados em
`resultados_consolidados_heuristica.md` continuam válidos — estatisticamente equivalentes aos
números pós-otimização). Terceira frente de ataque nesta sessão (restart, operador, performance) a
não produzir ganho líquido em escala — sinal de que o gargalo real do gap remanescente em
`kro124p.1/2/3` é estrutural (tamanho do espaço de busca), não vai ser resolvido por mais ajuste
fino dentro do orçamento justo de 3s.

## 40. Execução final e completa (Tarefa #104) + diagnóstico ESC47/bimodalidade (Tarefas #88/#105, 08/08/2026)

Carlos: "roda todos os resultados completos, todas as execuções e todas as instâncias
documentadas e vamos partir para a escrita" — validação final antes de retomar a escrita.

### 40.1 Frente 1 — re-execução integral fresca das 282 instâncias

`rerun_frente1_282_chunk.py` (novo, reconstrói a metodologia de `comparacao_282_FORTALECIDA.csv`
— construção original + busca local forte MST-completa+edge-swap+ILS, `busca_local_arvore.py` —
comparada contra o PCGLNS fresco via subprocess Julia). Resultado: **282/282 sem erro, 0
divergência de FO recomputado (diff=0,0 em 100% dos casos), 0 violações estruturais/Π, 282/282
vitórias**. Lado determinístico (`fo_forte`) bate byte-a-byte com o CSV antigo (confirma que o
código da Frente 1 não foi tocado por nenhuma mudança desta sessão, toda concentrada em
`pcgtsp_comparison/` pra Frente 2). Média/mediana agregada: **-0,6468%/-0,6802%** (levemente
diferente do -0,72% anterior só por variância própria do PCGLNS entre execuções, não por mudança
de código). Por categoria: regular -0,86%, irregular -0,69%, hole -0,30%, esicup\_nomeada -0,68%
— todas 50/50 ou 132/132 vitórias. `rerun_frente1_282_FINAL.csv` é o novo arquivo oficial
(`comparacao_282_FORTALECIDA.csv` mantido como registro histórico).

### 40.2 Frente 2 — RESUMO consolidado do código v19+perf (Tarefa #100)

Agregado por instância (média de 10 seeds) de `rerun_v19_perf_10seeds_FULL.csv` (o CSV fresco da
Seção 39) em `variancia_10seeds_33_instancias_v19perf_RESUMO.csv`. **Correção importante**: a
contagem de "9/33 vitórias/empates" citada em resumos anteriores da sessão estava ERRADA — a
contagem correta, reverificada diretamente do CSV com critério delta≤0, é **7/33** (`ESC07, ESC12,
ESC25, ESC63, ESC78, br17.10, prob.100`) — os mesmos 7 nomes já citados no texto anteriormente, só
o número "9" estava incorreto (erro de transcrição num resumo gerado por compactação de contexto).
Não afeta nenhuma decisão de adoção já tomada, só a citação textual.

### 40.3 Significância estatística final (`significancia_estatistica.py` atualizado)

Rodado com os dados frescos de ambas as frentes:

- **Frente 1 (282, fresca)**: p=5,36×10⁻⁴⁸, r=-1,00 (todas as 4 categorias também p<2×10⁻¹⁵,
  r=-1,00) — o maior effect size possível, confirmado de novo com dados 100% frescos.
- **Frente 2 TOTAL (33, v19+perf)**: média +3,02%, mediana +0,69%, Wilcoxon p=2,27×10⁻⁴
  (significativamente PIOR que o PCGLNS, como sempre foi o caso), r=+0,78, IC95%[+1,12%,+5,36%].
- **Frente 2 excluindo p43.2/p43.3 (n=31)**: média +1,70%, mediana +0,56%, p=6,46×10⁻⁴, r=+0,75,
  IC95%[+0,55%,+2,94%].

Números praticamente idênticos aos do `v19` pré-otimização (confirma de novo que a otimização de
performance da Seção 39 é neutra em qualidade, só mais rápida).

### 40.4 Diagnóstico de causa raiz: por que `p43.2`/`p43.3` são bimodais e `ESC47` é instável

Tarefas #88/#105 nunca fechadas a nível de causa raiz (só descrição empírica até agora). Análise
nova: medido o **coeficiente de variação (CV% = desvio/média das 10 seeds)** de cada uma das 33
instâncias como proxy quantitativo de multimodalidade, cruzado com a **densidade de precedência**
(pares Π por grupo) de cada uma.

**Achado 1 (CV% isola `p43.2`/`p43.3` de forma dramática).** `p43.2`=33,5% e `p43.3`=31,2% de CV —
o 3º colocado (`prob.100`) fica em só 4,6%, quase 7× menor. Todas as outras 30 instâncias ficam
abaixo de 4,6%, a maioria abaixo de 2%. Não é uma questão de grau — `p43.2`/`p43.3` são
qualitativamente diferentes de todo o resto do conjunto, exatamente como o rótulo "bimodal" (usado
desde a Seção 33) sempre sugeriu, agora quantificado.

**Achado 2 (bimodalidade aparece em densidade de precedência INTERMEDIÁRIA dentro da família
`p43`).** As 4 variantes `p43.1-4` (mesmo prefixo/origem PCGTSPLIB, tamanhos e matrizes parecidos
mas não idênticos) têm densidade crescente: `p43.1`=0,256 (11 pares) → `p43.2`=0,791 (34 pares) →
`p43.3`=2,233 (96 pares) → `p43.4`=11,535 (496 pares). Só as 2 do MEIO são bimodais; `p43.1`
(quase sem precedência) e `p43.4` (precedência pesada) têm CV≈0%. Hipótese consistente com os
dados: com poucos pares Π, a precedência não separa duas ordens macro-alternativas (convergem pro
mesmo ótimo de qualquer forma); com muitos pares Π, a precedência é restritiva o bastante pra
eliminar uma das alternativas (só resta uma estrutura factível de boa qualidade); numa faixa
intermediária, duas estruturas macro-distintas permanecem simultaneamente factíveis E
comparativamente boas, mas a transição entre elas exige um rearranjo coordenado grande demais pro
`double-bridge` (4-opt) atingir de forma confiável dentro do orçamento de 3s.

**Achado 3 (densidade intermediária sozinha NÃO basta — contra-exemplo direto).** `ry48p.3` tem
densidade 2,750 (muito perto da de `p43.3`, 2,233) e tamanho comparável (48 grupos vs. 43), mas
CV=0,32% — nenhum sinal de bimodalidade. Logo a explicação não é "densidade intermediária em
geral", é uma interação específica entre a densidade E a estrutura geométrica/de distância
particular da família `p43` (não replicada em `ry48p`). Fica como hipótese corroborada pelos dados
disponíveis, não como mecanismo completamente provado — checar a fundo exigiria inspecionar
diretamente as duas trajetórias/ordens concorrentes encontradas pelo ILS em `p43.2`/`p43.3`, não
tentado aqui por relação de esforço/retorno (a caracterização estatística já é honesta e
específica o bastante pra Discussão do artigo).

**Achado 4 (`ESC47` é uma versão mais fraca do mesmo fenômeno, não um caso à parte).** CV=4,2% (4º
lugar, ordens de grandeza abaixo de `p43.2`/`p43.3` mas destacado do "chão" de <2% do resto),
densidade 0,667 (bem na faixa intermediária que caracteriza `p43.2`/`p43.3`), 48 grupos (mesma
ordem de grandeza de `p43`). Consistente com a mesma dinâmica em versão mais branda — explica por
que `ESC47` sempre foi o mais sensível a mudanças no mecanismo de restart/sondagem entre todas as
versões `v14`-`v19` (Seções 37/39), sem nunca exibir uma separação de bacias tão nítida quanto
`p43.2`/`p43.3`. Gap absoluto atual (v19+perf): **+0,69%**, um dos menores do conjunto — deixou de
ser um "problema" em magnitude, mesmo permanecendo estruturalmente instável.

**Contraste com `prob.100`**: CV=4,6% (levemente ACIMA do de `ESC47`), mas `prob.100` só ganha
(-5,52%) — a instabilidade existe mas nunca chega a cruzar pra derrota, porque a pior das 10
sementes ainda bate o PCGLNS. Mostra que instabilidade de busca (CV alto) e desempenho relativo
(delta) são dimensões independentes — uma instância pode ser instável e ainda vencer.

Conclusão para a Discussão do artigo: bimodalidade/instabilidade não é um bug nem uma fraqueza
generalizável do mecanismo — é uma propriedade emergente de certas combinações específicas de
tamanho/densidade de precedência/geometria de distância, presente em só 2-3 das 33 instâncias
testadas, quantificável (CV%) e parcialmente (não totalmente) explicada pela densidade de
precedência.
