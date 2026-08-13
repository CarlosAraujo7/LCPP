# Guia de Estilo e Formatação EJOR — prompt para a revisão geral do artigo

Documento de referência para a futura revisão de escrita e organização do artigo LCPP. Reúne as
regras oficiais do *European Journal of Operational Research* (Elsevier/EURO), as convenções da
classe LaTeX `elsarticle` e práticas comuns em papers de OR aceitos no periódico. Onde uma regra é
oficial e verificável, está marcada como tal; onde é convenção/prática comum (não uma regra escrita
pelo periódico), está marcada como recomendação.

Fontes consultadas: Guide for Authors do EJOR (Elsevier/ScienceDirect), página oficial "Highlights"
da Elsevier, documentação da classe `elsarticle` (elsdoc), diretrizes da EURO para seus periódicos,
e material de orientação sobre o que editores do EJOR valoram em submissões.

---

## 1. Estrutura macro do artigo

O EJOR não prescreve uma lista fixa e obrigatória de seções (diferente de periódicos com formato
estruturado tipo IMRAD rígido). Mas o padrão amplamente seguido em papers de Theory and Methodology
e Innovative Applications — as duas categorias mais próximas do nosso artigo — é:

1. Introdução (contextualização, motivação, contribuições explicitadas em lista ou parágrafo)
2. Revisão de literatura (posicionamento contra trabalhos relacionados; pode vir separada ou
   embutida na Introdução em papers mais curtos — separada é mais seguro para EJOR)
3. Definição/formalização do problema
4. Método proposto (a contribuição central: modelo, algoritmo, heurística)
5. Configuração experimental (dados, protocolo, métricas, ambiente)
6. Resultados e discussão
7. Conclusão (síntese, limitações, trabalhos futuros)
8. Seções obrigatórias de fechamento (CRediT, Declaration of Competing Interest, Data Availability,
   Funding, Acknowledgements — ver Seção 6)

Nosso artigo já segue essa espinha dorsal. Ponto a revisar na passada geral: confirmar que cada
título de seção comunica o conteúdo por si só, sem depender do título anterior para fazer sentido
(um editor folheando o sumário deve entender o argumento do artigo só pelos títulos).

**Convenção de título de seção**: título curto, substantivo, sem verbo, sem dois-pontos
desnecessário. Preferir "Configuração Experimental" a "Como Configuramos os Experimentos". Evitar
títulos de seção que sejam frases completas ou que soem a subtítulo de relatório interno (ex.:
"Resultados Finais e Considerações Sobre o Que Foi Feito" é longo demais; "Resultados e Discussão" é
o padrão do periódico).

---

## 2. Título do artigo

Regra oficial (Guide for Authors): título deve ser conciso e informativo; evitar abreviações e
fórmulas, a menos que sejam de uso amplamente estabelecido.

Recomendações de prática (não regra escrita, mas convenção observável em papers aceitos):
- Evitar títulos com duas partes separadas por dois-pontos quando uma frase única resolve; usar o
  formato "Tema Principal: Especificação" só quando as duas partes agregam informação distinta (o
  nosso título atual, "Uma Estratégia Híbrida para Otimização de Trajetória de Corte a Laser: o LCPP
  como Especialização Geométrica do PCGTSP", é longo — vale testar uma versão mais enxuta na
  revisão, por exemplo cortando "Uma Estratégia Híbrida para" e liderando com o que é
  tecnicamente novo).
- Incluir os termos de busca que um leitor da área usaria (PCGTSP, precedence-constrained, cutting
  path) — isso também alimenta os Highlights e a indexação.
- Evitar termos de marketing ("inovador", "eficiente", "poderoso") no título; deixar o resultado
  falar nos Highlights/Abstract.

---

## 3. Abstract

Regra oficial: deve ser conciso e factual, afirmando objetivo, resultados principais e conclusões.
Deve funcionar sozinho (é frequentemente exibido separado do artigo). Evitar citações; se
essenciais, citar autor(es) e ano. Evitar abreviações não padronizadas sem defini-las no próprio
abstract.

O abstract atual (~250 palavras, já ajustado na Seção #139 do histórico) segue essa regra. Pontos a
reverificar na revisão geral:
- Todo número citado no abstract (100%, -0,65%, p-valor etc.) precisa aparecer, idêntico, no corpo
  do artigo — qualquer divergência é a primeira coisa que um revisor confere.
- O abstract não deve prometer mais do que a Seção de Resultados entrega; e não deve omitir a
  ressalva honesta (ex.: o resultado neutro no conjunto de 50 instâncias) só para soar mais forte —
  isso é visto como red flag por revisores experientes, não como fraqueza.

---

## 4. Highlights

Regra oficial, confirmada na página da Elsevier ("Highlights of journal articles"):
- 3 a 5 bullet points.
- Cada um com **no máximo 85 caracteres, contando espaços**.
- Sem jargão, siglas ou abreviações — devem ser legíveis por um público geral da área, não só por
  especialistas no subtema.
- Devem capturar resultados novos e métodos novos usados, funcionando como "elevator pitch": não
  tentar resumir todas as ideias, só as que um mecanismo de busca ou um leitor rápido precisa ver.
- Enviados como arquivo Word separado no sistema de submissão (não fazem parte da revisão por
  pares em si, mas compõem o PDF final).

O artigo já tem 4 highlights dentro do limite de caracteres (Seção #138 do histórico). Reconferir
na revisão geral se cada um ainda é verdadeiro após as mudanças desta rodada (ex.: o highlight que
menciona vitória em 282/282 continua exato; considerar se vale trocar um dos quatro por uma menção
ao VNS como segundo baseline, já que isso cresceu bastante no trabalho).

---

## 5. Palavras-chave (Keywords)

- A primeira palavra-chave deve vir da lista oficial de categorias do EJOR (nosso artigo já usa
  "(D) Routing", correto).
- 4 a 6 palavras-chave é a faixa usual; nem uma lista muito curta (pouco indexável) nem muito longa
  (dilui foco).
- Evitar repetir literalmente palavras já no título — key-words devem ampliar a superfície de busca,
  não duplicá-la.

---

## 6. Elementos obrigatórios do EJOR (checklist)

Confirmado no Guide for Authors: o EJOR exige especificamente, além do corpo do artigo:

- [x] **Highlights** — presente.
- [ ] **Graphical abstract** — opcional mas incentivado ("its use is encouraged as it draws more
  attention to the online article"); o artigo atualmente não tem um. Vale considerar para a revisão
  geral: uma figura única resumindo o pipeline (QuadTree → grafo de precedência → busca local →
  comparação contra PCGLNS/VNS) funcionaria bem como graphical abstract.
- [x] **CRediT authorship contribution statement** — presente.
- [x] **Declaration of Competing Interest** — presente.
- [x] **Declaration of Generative AI use** — presente (recomendado dado o uso de assistente neste
  projeto; o Guide for Authors da Elsevier pede essa declaração desde 2023).
- [ ] **Data and Code Availability statement** — presente mas com placeholder ("[Insert Repository
  Link/DOI]"); precisa do link real antes da submissão. Isso é checado ativamente por editores do
  EJOR hoje em dia (dado o texto oficial: "formatting, structure, and required statements should be
  right on the first draft").
- [ ] **Funding** — presente mas com placeholder; mesmo ponto.
- [x] **Acknowledgements** — presente.

---

## 7. Estilo de escrita e tom

Esta é a seção que mais conecta com a preocupação recorrente do Carlos sobre o texto soar "tom de
relatório" em vez de "tom de paper" (pendência já registrada, tarefa #145). Convenções de prática
(não regras escritas, mas o que diferencia texto de periódico de texto de relatório técnico):

**Registro formal, mas não passivo em excesso.** OR/EJOR aceita bem o "we" (ou "propomos"/"nós"
em português) para ações dos autores ("propomos uma heurística...", "avaliamos..."), reservando
voz passiva para descrever o objeto de estudo, não a ação de pesquisa. Um relatório tende a narrar
o processo cronologicamente ("primeiro tentamos X, depois percebemos Y, então corrigimos Z"); um
paper reorganiza o mesmo conteúdo por argumento lógico, não por ordem cronológica de descoberta —
o processo de tentativa e erro fica implícito ou vira, no máximo, uma nota de rigor metodológico
breve, não a estrutura narrativa da seção.

**Afirmações calibradas à evidência.** Nunca afirmar mais do que o dado sustenta — isso já é
princípio deste projeto ("sem inventar ou supor") e é também exatamente o que revisores de EJOR
cobram. Preferir "o resultado é consistente com X" a "isso prova X", a menos que seja de fato uma
prova formal (proposição/teorema).

**Evitar excesso de listas com marcadores no corpo do texto.** Um dos sinais mais fortes de "tom de
relatório" é abusar de bullet points para o que deveria ser prosa argumentativa. Listas são
apropriadas para: Highlights (obrigatório), enumeração de contribuições na Introdução (comum e
aceito), possivelmente a lista de limitações/trabalhos futuros na Conclusão. Fora isso, preferir
parágrafos corridos com conectivos lógicos ("Como consequência...", "Isso sugere que...", "Ainda
assim..."), que é como resultados são discutidos em Results and Discussion de OR.

**Densidade de citação própria vs. de terceiros.** Revisar se toda seção de discussão de resultado
ancora a interpretação em literatura (não só em dados próprios) — isso é o que distingue "aqui estão
os números" (relatório) de "aqui está o que os números significam à luz do que já se sabe" (paper).

**Consistência de tempo verbal**: resultados obtidos neste trabalho → passado ("a heurística venceu
em 282/282 casos"); fatos estabelecidos/gerais → presente ("o PCGTSP generaliza o TSP clássico").
Não alternar os dois sem motivo dentro do mesmo parágrafo.

**Evitar hedging redundante.** Uma ressalva por afirmação é rigor; três formas diferentes de dizer a
mesma ressalva na mesma frase é excesso e pesa a leitura.

---

## 8. Notação matemática e formalismo

- Definir todo símbolo na primeira ocorrência, mesmo os "óbvios" (n, Π, Δ) — já seguido no artigo,
  manter.
- Preferir ambiente `definition`/`proposition`/`theorem` (já configurados no `main.tex`) para
  qualquer afirmação formal, em vez de embutir a definição em prosa corrida.
- Consistência de notação entre seções: conferir na revisão geral se, por exemplo, Δ sempre
  significa a mesma coisa (gap percentual heurística-vs-baseline) em todas as tabelas novas e
  antigas — o apêndice novo introduzido nesta rodada precisa estar 100% alinhado com a notação já
  estabelecida nas seções anteriores.

---

## 9. Tabelas e figuras

- Estilo `booktabs` (`\toprule`/`\midrule`/`\bottomrule`, sem linhas verticais) — já seguido, é o
  padrão esperado em periódicos Elsevier de OR; manter em qualquer tabela nova.
- Legenda de tabela vem **acima** da tabela; legenda de figura vem **abaixo** da figura — convenção
  Elsevier padrão, conferir se todas as tabelas/figuras do artigo seguem isso.
- Toda tabela/figura deve ser referenciada e comentada no texto antes ou logo após aparecer — nunca
  "solta" sem uma frase que diga ao leitor o que olhar nela.
- Evitar tabelas muito largas com fonte reduzida no corpo principal (aceitável nos apêndices, como
  já fizemos com `\footnotesize` nas tabelas de 282/50 instâncias); no corpo, preferir resumir e
  deixar o detalhe completo para o apêndice.

---

## 10. Espaçamento e densidade visual — ponto concreto para a revisão

Este é provavelmente o ponto mais acionável da pergunta sobre "espaço vazio entre as seções". A
classe `elsarticle` no modo `final` (o que usamos: `\documentclass[final,3p,times,11pt,authoryear]`)
já produz um layout compacto por definição — é o modo que simula a diagramação final publicada, mais
denso que o modo `review` (usado só para submissão em revisão por pares, com espaçamento duplo e
numeração de linha, nunca para a versão final). Isso já é a escolha certa para o estágio atual.

Mas o `main.tex` atual tem várias reduções **manuais**, abaixo do razoável até para o modo `final`,
que valem revisão agora que a contagem de páginas deixou de ser restrição:

```
\onehalfspacing                                    % 1.5, ok como está — mais espaçado que o padrão
                                                     % compacto do modo final; não precisa mudar
\setlength{\textfloatsep}{8pt plus 2pt minus 2pt}   % padrão LaTeX ~20pt — está bem abaixo
\setlength{\floatsep}{6pt plus 2pt minus 2pt}       % padrão LaTeX ~12pt — está bem abaixo
\setlength{\intextsep}{6pt plus 2pt minus 2pt}      % padrão LaTeX ~12pt — está bem abaixo
\setlength{\abovecaptionskip}{4pt}                  % padrão Elsevier ~10pt — está abaixo
\setlength{\belowcaptionskip}{2pt}                  % geralmente 0pt-6pt — próximo do razoável
\setlist{nosep,topsep=2pt,itemsep=1pt,parsep=0pt}   % bem mais apertado que o padrão de listas
```

Recomendação para a revisão geral: remover ou afrouxar essas seis linhas (voltar aos valores-padrão
do `elsarticle`/LaTeX, ou a algo intermediário) para que tabelas, figuras e listas tenham a
respiração visual normal de um paper publicado, em vez do adensamento que fazia sentido quando o
artigo precisava caber num orçamento de páginas apertado. Espaçamento entre seções em si
(`\section`/`\subsection`) não está sendo customizado no `main.tex` — esse já vem do padrão da
classe e não precisa de ajuste.

---

## 11. Citações e referências

- Estilo autor-data (Harvard), via `elsarticle-harv` — já em uso, é uma opção válida e comum em
  EJOR (o periódico aceita tanto numérico quanto autor-data; autor-data é mais legível em texto
  corrido e mais comum em papers de metodologia/aplicação, então a escolha atual está alinhada).
  Manter consistência: nunca misturar `\citep`/`\citet` de forma inconsistente com o mesmo tipo de
  referência (checar isso especificamente na revisão geral, é um erro fácil de escapar).
- Evitar strings de citação muito longas sem comentário (">3 citações seguidas sem diferenciar o que
  cada uma contribui" é outro sinal de tom de levantamento bibliográfico em vez de discussão
  crítica).
- Auto-citação: revisar se as citações a `junior2023evolutionary` (trabalho anterior da mesma linha)
  estão claramente enquadradas como contexto histórico, não infladas para parecer mais robustas do
  que o corpo de literatura externa.

---

## 12. O que costuma levar à rejeição sem revisão, ou a revisão pesada, no EJOR

Do próprio posicionamento editorial do periódico (Guide for Authors / práticas reportadas por
editores):
- Ausência de uma contribuição metodológica clara e nova — não basta aplicar método conhecido a um
  problema novo sem avanço na própria OR; o triângulo PCGTSP-HCPP-RPP (Proposição 1) é exatamente o
  tipo de ancoragem teórica que o EJOR espera ver explicitada, não deixada implícita.
- Inglês (ou, no nosso caso, redação em geral) abaixo do padrão — reforça a importância desta
  revisão de estilo antes da tradução final para inglês.
- Elementos obrigatórios faltando ou incompletos no primeiro envio (Seção 6 acima) — o próprio
  Guide for Authors afirma que isso deve estar certo já na primeira versão, não corrigido depois.
- Posicionamento fraco contra a literatura mais próxima — nosso artigo já faz isso explicitamente
  contra Khachay et al. 2023/2024 e Zhang et al. 2024; manter esse padrão de diferenciação explícita
  em qualquer seção nova.

---

## 13. Checklist rápido para aplicar na revisão geral

1. Reler cada título de seção sozinho, fora de contexto — faz sentido sem o anterior?
2. Título do artigo: testar uma versão mais curta.
3. Abstract: todo número bate com o corpo do texto?
4. Highlights: ainda refletem o que há de mais novo após esta rodada (VNS universal, ablações)?
5. Preencher os placeholders de Data Availability e Funding.
6. Considerar um graphical abstract.
7. Passar o artigo procurando parágrafos que narram cronologicamente o processo de pesquisa em vez
   de argumentar por resultado — reescrever por lógica, não por ordem de descoberta.
8. Contar bullet points fora de Highlights/Introdução/Conclusão — reduzir para prosa onde possível.
9. Reverter/afrouxar os seis comandos de espaçamento listados na Seção 10.
10. Checar consistência de `\citep` vs `\citet` e de notação matemática entre seções antigas e as
    adicionadas nesta rodada (apêndice, Seção de VNS universal, ablação de densidade).
