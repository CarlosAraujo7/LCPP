# Análise da dissertação do Guilherme — foco na Seção 2.5

**Atividade extra, paralela ao andamento principal** (que está pausado —
ver marca de pausa em `plano_pesquisa_reformulacao.md`). Documento:
"Hybrid Geometric–Graph Optimization for Large-Scale Laser Cutting Path
Planning", Guilherme Nepomuceno de Carvalho, 108 páginas, criado
30/07/2026. É a dissertação/tese que descreve, com aparato formal completo,
a MESMA heurística híbrida (QuadTree → KNN/KD-tree → MST → DFS ciente de
precedência → refino local) que fundamenta o artigo EJOR e todo o trabalho
desta sessão.

## Escopo pedido

Verificar com rigor a **Seção 2.5 — "Computational Complexity of LCPP"**
(subsecções 2.5.1-2.5.4, páginas 43-47): está correta? Está suficiente?

## Resumo do que a Seção 2.5 afirma

1. **2.5.1 (Versão de decisão, LCPP-Dec):** dado um conjunto de contornos,
   relação de precedência Π, velocidades, tempo de perfuração e um
   orçamento B, pergunta se existe um tour de corte Π-factível com tempo
   total ≤ B. Verificar um tour candidato é polinomial ⟹ LCPP-Dec ∈ NP.
2. **2.5.2 (NP-difícil via redução geométrica):** reduz o RTSP planar
   (TSP com métrica retilínea/Manhattan, NP-completo) para LCPP-Dec, no
   caso restrito de 1 candidato por contorno, sem precedência, contornos
   idênticos.
3. **2.5.3 (Consequências e casos tratáveis):** implicações para desenho de
   algoritmos + 3 casos especiais polinomiais (precedência total + 1
   candidato; precedência total + múltiplos candidatos via DP; instâncias
   de tamanho constante).
4. **2.5.4 (Síntese conceitual):** liga o resultado de volta à escolha
   metodológica do trabalho (LCPP de candidato único ≅ TSP métrico com
   precedência; com discretização de múltiplos candidatos ≅ GTSP métrico
   com precedência) — **é exatamente a mesma conexão LCPP↔PCGTSP que
   estabelecemos nesta sessão via pesquisa bibliográfica independente**
   (ver `plano_pesquisa_reformulacao.md`, Seção 1). Boa notícia: as duas
   frentes (a pesquisa desta sessão e a dissertação do Guilherme) chegam à
   mesma conclusão teórica por caminhos diferentes.

## Verificação matemática, passo a passo

O núcleo da prova é a transformação φ(x,y) = (x+y, x−y), usada para
converter distância Manhattan (L1, do RTSP) em distância Chebyshev (L∞, do
LCPP). **Refiz essa conta de forma independente, sem assumir que está
certa:**

Sejam Δx = xᵢ−xⱼ, Δy = yᵢ−yⱼ. Então φ(pᵢ)−φ(pⱼ) = (Δx+Δy, Δx−Δy), e a
afirmação é que max(|Δx+Δy|, |Δx−Δy|) = |Δx|+|Δy| para quaisquer Δx, Δy
reais. Testei nos 4 quadrantes de sinal (Δx,Δy ambos ≥0; Δx≥0,Δy<0; e por
simetria os outros dois) e a identidade se confirma em todos — é a conhecida
transformação "rotaciona 45°" que converte L1 em L∞ (usada de forma padrão
em geometria computacional para reduções entre variantes L1/L∞ de
problemas geométricos). Conferi também numericamente com 3 pares de pontos
distintos (ex.: (0,0)/(2,1) → max(3,1)=3 = |2|+|1|=3). **A identidade está
correta.**

A partir daí, o resto da redução é mecânico e eu conferi cada etapa:
- Escala por 4 preserva a distinção dos pontos e garante contornos
  (quadrados unitários) com interiores disjuntos (distância mínima 4 entre
  centros, quadrado tem "raio" 0,5 — margem folgada, embora a dissertação
  não explicite esse cálculo de margem, só afirme a conclusão).
- Tempo de corte por contorno = perímetro/vc = 4/1 = 4 (correto, com
  τp=0).
- A equivalência final B′ = 4B + 4n: confirmei que o tempo total de
  deslocamento de QUALQUER permutação/tour é exatamente 4× o comprimento do
  mesmo tour medido em Manhattan (pela identidade acima), então o mínimo
  também escala por 4 — a equivalência "RTSP ≤ B ⟺ LCPP ≤ 4B+4n" **é
  válida**.
- A extensão "Π=∅ é caso especial do Π geral, logo NP-difícil implica
  NP-difícil em geral" é logicamente correta (mesmo argumento vale,
  implicitamente, para vx=vy⊂caso ponderado geral e para 1
  candidato⊂múltiplos candidatos — a dissertação não formaliza essas duas
  extensões explicitamente, só a de Π, mas a lógica se aplica igual).

**Verifiquei a citação central via busca:** Garey, Graham & Johnson,
"Some NP-complete geometric problems" (STOC 1976, pp. 10-22) — confirmado
que esse artigo **de fato prova NP-completude do TSP retilíneo/Manhattan
para pontos no plano** (o abstract do próprio artigo diz isso
explicitamente: cobre Steiner tree E TSP retilíneos no mesmo artigo). É a
citação padrão/correta da literatura para essa afirmação especificamente
(aparece como problema ND22 no apêndice do livro Garey & Johnson 1979). Não
é confundível com Papadimitriou 1977 (que é sobre Euclidiana genuína, um
resultado diferente e tecnicamente mais delicado por causa de distâncias
irracionais). **Citação correta.**

## Veredito sobre correção

**A Seção 2.5 está matematicamente correta.** A redução é válida, bem
construída, e é a forma canonicamente correta de provar NP-dificuldade
(mostrar dificuldade no caso mais restrito possível, daí generalizar) — na
verdade é uma prova mais completa e autocontida do que costuma aparecer em
capítulos de fundamentação de dissertação (muitos só citam dificuldade sem
prova; aqui há uma redução explícita, conferível linha a linha). A citação
central foi verificada e está correta.

## Veredito sobre suficiência

**Essencialmente suficiente, com 3 ressalvas menores (nenhuma invalida a
seção):**

1. **2.5.1 não deixa explícito que |Sᵢ| (candidatos por contorno) precisa
   ser polinomial no tamanho da entrada** para o argumento de pertinência a
   NP se sustentar (um certificado de tamanho exponencial quebraria isso).
   Dado que a Seção 2.2.7 já assume discretização em conjuntos finitos,
   isso provavelmente está implícito no resto do texto, mas não é dito
   explicitamente dentro da própria 2.5.1 — vale uma frase a mais.
2. **O terceiro caso tratável de 2.5.3** ("instâncias de tamanho constante
   ⟹ métodos exatos são polinomiais no tamanho da entrada, com dependência
   exponencial na constante") é verdadeiro, mas é uma observação genérica
   que vale para QUALQUER problema NP-difícil — não diz nada específico
   sobre a estrutura do LCPP. Não é um erro, só é um item de conteúdo baixo
   comparado aos outros dois bullets (que de fato exploram estrutura real:
   ordem total + DP).
3. **A discussão de aproximabilidade em 2.5.3(ii) é só um ponteiro breve**
   para a Seção 4.2.5 (razoável, evita duplicar conteúdo) — mas por isso
   mesmo a avaliação completa da seção 2.5 exige checar se a 4.2.5 cumpre
   a promessa. Fui conferir (abaixo) — e é aí que apareceu o achado mais
   importante desta análise, embora tecnicamente fora do escopo estrito da
   2.5.

## Achado relevante fora do escopo pedido, mas que julgo importante reportar

Ao seguir o ponteiro de 2.5.3 até a **Seção 4.2.5 ("Formal guarantees under
simplified assumptions")**, encontrei:

- **Proposition 2 (2-aproximação via doubled-tree):** correta, honesta, e
  com uma ressalva bem colocada — o próprio texto avisa que essa garantia
  "não se estende automaticamente ao grafo esparsificado por KNN
  implementado... nenhuma garantia de fator constante é reivindicada para o
  método implementado completo." Isso é boa prática científica.
- **Proposition 3 (Feasibility with precedence):** "Para um DAG de
  precedência Π geral, o DFS ciente de elegibilidade devolve um tour
  factível em relação a Π." Prova (sketch): "Um nó só é visitado depois que
  seus predecessores foram visitados, por construção."

**Esta Proposição 3 é exatamente a alegação que verificamos, nesta mesma
sessão, ser FALSA para o código realmente implementado** (`heuristic_core.py`,
antes da correção de hoje): testei empiricamente com 653 pares de
precedência em 50 instâncias com furo e encontrei **100% de violação**
antes da correção (Seção 11-13 do plano de pesquisa) — o traversal real não
tinha NENHUMA checagem de elegibilidade em lugar nenhum, ao contrário do que
a Proposição 3 (e também a Seção 5 do artigo EJOR, redigida de forma
semelhante) descreve. A "prova por construção" citada na dissertação
descreve a INTENÇÃO de design, não o que o código de fato fazia até esta
sessão.

Não é um erro dentro da Seção 2.5 propriamente (que é só sobre complexidade
computacional, não sobre garantias do algoritmo proposto), mas é uma
inconsistência real entre a dissertação e a implementação, no mesmo tema
que motivou boa parte do trabalho desta sessão — vale a pena o Guilherme
saber, e vale a pena decidir se a Proposição 3 precisa de uma ressalva
("...supondo que o traversal implementado de fato verifique elegibilidade,
o que não era o caso até a correção de 30/07/2026") ou se a implementação
dele (pode ser um código diferente do nosso `heuristic_core.py`) já fazia
essa checagem corretamente — isso eu não sei responder sem ver o código
correspondente da dissertação, que não foi anexado.

## Achado bônus, fora da Seção 2.5 (Seção 2.4, adjacente)

Ao ler o contexto imediatamente anterior à 2.5, notei a citação
"(Bern, 1970)" para embasar propriedades de grafos de proximidade (KNN,
triangulação de Delaunay). **Verificado via busca: quase certamente um erro
de ano/transcrição.** Marshall Bern (o autor mais plausível nesse contexto)
não tem publicação nenhuma em 1970 — geometria computacional como campo mal
existia nessa época (a tese fundadora de Shamos é de 1975). A referência
correta mais provável é **Bern & Eppstein, "Mesh Generation and Optimal
Triangulation"** (1992, revisado 1995), que cobre exatamente esse conteúdo
(Delaunay, grafos de Gabriel, KNN, fator de dilatação limitado). Vale o
Guilherme conferir e corrigir antes da defesa — é o tipo de erro que um
examinador pode pegar fácil.

## Propostas de revisão para as duas ressalvas menores (31/07/2026)

### Ressalva 1 — polinomialidade de |Sᵢ| não é explícita (Seção 2.5.1)

**Como está hoje:**

> Given a set of contours C, a precedence relation Π, cutting speed vc, axis
> speeds (vx, vy) (or va), piercing time τp, candidate entry points Si for
> each contour, and a budget B > 0, the decision version LCPP-Dec asks
> whether there exists a feasible cutting tour that respects Π and whose
> total operating time does not exceed B.
>
> Given a candidate tour, both feasibility with respect to precedence
> constraints and total time can be verified in polynomial time by
> evaluating the routing cost and summing the cutting and travel
> components. Hence, LCPP-Dec belongs to the class NP.

O problema: pertencer a NP exige DUAS coisas — (a) um certificado de
tamanho **polinomial**, e (b) verificação em tempo polinomial. O texto só
argumenta (b) explicitamente; (a) fica implícito (assume-se que |Sᵢ| é
pequeno o bastante, mas isso nunca é dito).

**Como ficaria melhor** (mudança em duas frases, mínima e cirúrgica):

> Given a set of contours C, a precedence relation Π, cutting speed vc,
> axis speeds (vx, vy) (or va), piercing time τp, candidate entry points Si
> for each contour **— with |Si| polynomially bounded in the encoding size
> of the instance, consistent with the discretization introduced in Section
> 2.2.7 —**, and a budget B > 0, the decision version LCPP-Dec asks whether
> there exists a feasible cutting tour that respects Π and whose total
> operating time does not exceed B.
>
> **A certificate consists of a sequence of contours together with one
> selected entry point per contour; since each |Si| is polynomially
> bounded, this certificate has size polynomial in the input encoding.**
> Given such a certificate, both feasibility with respect to precedence
> constraints and total time can be verified in polynomial time by
> evaluating the routing cost and summing the cutting and travel
> components. Hence, LCPP-Dec belongs to the class NP.

### Ressalva 2 — terceiro caso tratável de 2.5.3 é genérico demais

**Como está hoje:**

> • Constant-size instances. If |C| ≤ C for fixed C, exact methods (brute
> force or MILP) are polynomial in the input size, albeit with exponential
> dependence on C.

O problema: essa afirmação vale para **qualquer** problema em NP (é a
definição de tratabilidade paramétrica trivial por tamanho total) — não
usa nada específico da estrutura do LCPP, ao contrário dos outros dois
bullets da mesma lista (que exploram ordem total + DP de verdade).

**Como ficaria melhor** (proposta: trocar por um parâmetro estrutural
realmente específico do LCPP — profundidade de aninhamento ou largura de
precedência —, que além de mais informativo **conecta diretamente com o
parâmetro Nmax da própria QuadTree usada no pipeline implementado,
Seção 4.2.1**):

> • Bounded nesting depth / precedence width. If the precedence DAG Π has
> bounded depth d (e.g., piece boundaries with directly-nested holes
> correspond to d ≤ 2, as is typical of planar nesting layouts) or bounded
> antichain width w (at most w contours simultaneously eligible), the
> eligibility-aware traversal can be combined with exact or
> dynamic-programming methods within each level in time polynomial in |C|
> for fixed d or w. This offers a tractability boundary directly tied to
> the geometric structure of nesting layouts, rather than a generic
> constant-size argument, and connects naturally to the QuadTree leaf-size
> parameter Nmax used in the implemented pipeline (Section 4.2.1).

Isso é uma sugestão, não a única forma de melhorar — o ponto central é só
trocar uma observação genérica (verdadeira mas vazia de conteúdo
LCPP-específico) por uma que reflita a estrutura real do problema
(aninhamento raramente profundo em layouts de nesting reais) e ainda
amarre de volta ao próprio método do capítulo 4.

## Pendências (retomar só após a pausa)

- **Investigar por que violações de Π nunca apareceram nos testes
  anteriores do nosso próprio projeto** (por que "não tinha problema com
  isso com as nossas instâncias" antes desta sessão) — Carlos pediu para
  isso ficar registrado como tarefa e só ser feito quando ele disser
  "vamos voltar aos trabalhos". Ver task tracker (#27).

## Conclusão

A Seção 2.5, no seu escopo estrito, está **correta e essencialmente
suficiente** — prova válida, bem construída, citação central verificada.
As duas ressalvas de suficiência são menores (explicitação de |Sᵢ|
polinomial; um bullet genérico). O achado mais importante desta análise
está tecnicamente FORA da 2.5 (é a Proposição 3, Seção 4.2.5) — mas é
diretamente relevante para o trabalho desta sessão e para a credibilidade
do conjunto da dissertação, então decidi reportar de qualquer forma.
