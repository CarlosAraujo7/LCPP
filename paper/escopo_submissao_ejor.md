# Escopo de prontidão para submissão ao EJOR (Tarefa #51)

Atualizado 07/08/2026, em resposta direta à pergunta do Carlos: "esses resultados estão
suficientes para um artigo de periódico EJOR?"

## Veredito direto

**Os RESULTADOS (o conteúdo científico) já são muito provavelmente suficientes.** O que falta não
é mais pesquisa/otimização — é ESCREVER o que já foi produzido, e cuidar de itens mecânicos de
submissão Elsevier que ainda não foram tocados. As 5 lacunas que o próprio Carlos pediu para
fechar antes de retomar a escrita (Seção 27 do `plano_pesquisa_reformulacao.md`, 06/08) estão
TODAS fechadas hoje. Depois disso, mais 3 frentes de otimização computacional foram tentadas só
para testar se dava pra melhorar ainda mais a Frente 2 (11 versões no total: 8 de mecanismo de
restart, 2 de operador novo, 1 de performance) — nenhuma superou o resultado já fechado, o que é
evidência (não suposição) de que o número atual é estável, não um efeito de esforço insuficiente.

Isso não significa "aceitação garantida" — o EJOR aceita ~13% das submissões e os editores
relatam estar mais rigorosos nos últimos anos (fonte abaixo) — mas a barra de "pesquisa completa e
honesta o bastante para submeter à avaliação por pares" parece atingida.

## 1. O que está FECHADO (evidência, não opinião)

| Item | Status | Evidência |
|---|---|---|
| Contribuição teórica original (triângulo PCGTSP∩HCPP, RPP como caso Π=∅) | ✅ Fechado | Prova em 3 partes, `definicao_problema.tex`, compila limpo (Seção 27.3 do plano) |
| Diferenciação de Khachay et al. 2023 (mesmo periódico, tema adjacente) | ✅ Fechado | Trecho cirúrgico citando as 3 refs mais próximas, nenhuma toca HCPP/RPP (Seção 27.5) |
| Significância estatística da Frente 1 (282 instâncias) | ✅ Fechado | Wilcoxon p=5,4×10⁻⁴⁸, r=−1,00 (effect size máximo), IC 95% [−0,75%, −0,69%] exclui zero |
| Segundo baseline além do PCGLNS | ✅ Fechado | CP-SAT próprio + bounds do PCGTSP-BnB → 6 instâncias com ótimo (quase-)provado, heurística a 0-4,65% do ótimo real |
| Enquadramento editorial da Frente 2 (por que ela está no artigo mesmo perdendo) | ✅ Decidido | Seção 27.7 do plano — "teste de estresse fora do domínio geométrico", não o resultado central |
| Robustez do mecanismo de precedência (Π) | ✅ Fechado e escrito | `resultados.tex` §7.2 — 0 violações em 282+33 instâncias, verificação independente |
| Resultado central (Frente 1 vs. PCGLNS) | ✅ Fechado e escrito | `resultados.tex` §7.1 — 282/282 vitórias, −0,72% médio |
| Estabilidade do resultado da Frente 2 (v19) | ✅ Confirmada | 11 tentativas adicionais de melhoria (restart×8, operador×2, performance×1) nenhuma superou — não é preguiça, é saturação real dentro do orçamento justo de 3s |

## 2. O que FALTA — dividido em 3 categorias reais

### 2a. Escrita pura (dados já existem, só não estão em prosa/tabela no `.tex`)

- **`sections/resultados.tex`**: só §7.1-7.2 escritos. Faltam **4 subseções inteiras** (bloco
  `\pending{}` explícito no arquivo):
  - §7.3 — execução direta nas 33 PCGTSPLIB (progressão guloso→Or-opt+2-opt→ILS)
  - §7.4 — decisão sobre manter/remover a comparação legada com Junior et al. 2023 (ver 2c)
  - §7.5 — tempo computacional/escalabilidade (dados já nos CSVs, falta consolidar)
  - §7.6 — casos-limite: bimodalidade `p43.2`/`p43.3`, variância entre seeds
- **`sections/conclusao.tex`**: **0% escrita** — só um roteiro de 5 pontos em `\pending{}`. Um dos
  pontos (iv) já está **desatualizado**: cita "a prova formal completa... ainda pendente", mas essa
  prova foi fechada em 06/08 (item 1 da tabela acima) — precisa reescrever, não só preencher.
  Os pontos (i)-(iii)/(v) continuam válidos como roteiro. Depende de #60 estar consolidada primeiro
  (a conclusão deve refletir os números finais).
- **Abstract**: tem `\pending{}` próprio + número desatualizado ("+8,3%" de gap na Frente 2 — o
  número atual e final é **+3,04% médio / +0,69% mediano**, ou +1,72%/+0,47% excluindo as 2
  instâncias bimodais). Precisa reescrever o trecho final com os números do `v19`.
- **Número final da Frente 2 a usar em TODO o artigo**: `v19` — **+3,04% médio, +0,69% mediano,
  9/33 vitórias/empates** (330 execuções, 0 violações, Wilcoxon vs. versão anterior não
  significativo). Confirmado estável por 3 frentes de tentativa adicional sem sucesso em superá-lo.
  Todo lugar do artigo que ainda cita um número antigo (+8,79%, +8,3%, +7,90%, +4,95% etc. — o
  número mudou muitas vezes ao longo da sessão) precisa ser sincronizado com este.

### 2b. Diagnóstico menor pendente (não bloqueia escrita, fortalece a Discussão)

- **Tarefa #88 — causa raiz do gap residual de `ESC47`**: nunca formalmente diagnosticada a nível
  teórico (só descrita empiricamente). Não bloqueia nada, mas se um revisor perguntar "por que essa
  instância específica se comporta diferente", é melhor já ter a resposta do que descobrir durante
  a revisão. Custo baixo comparado a mais uma rodada de otimização.

### 2c. Decisão do Carlos pendente (não é trabalho técnico)

- **§7.4 — manter ou remover a comparação legada com Junior et al. 2023 (ABRKGA)**: é o próprio
  trabalho anterior dos autores (mesmo autor principal), já citado como "comparação secundária" na
  revisão de literatura. As tabelas completas por instância podem não ter sobrevivido à limpeza do
  projeto no início desta sessão (precisa verificar em `contexto_artigo_anterior.md` antes de
  prometer recomparação completa). Se mantida, é mais uma rodada de verificação; se removida, §7.4
  vira só uma frase de contexto na revisão de literatura (já lá) sem tabela nova.

### 2d. Mecânica de submissão Elsevier — NUNCA tocada nesta sessão

Levantado agora via pesquisa externa (relatório oficial EJOR/EURO 2025 + página de submissão
Elsevier), itens estruturais que o conteúdo científico não cobre:

- **Template**: o `.tex` atual usa `article` simples, não o `elsarticle` (template oficial
  Elsevier/EJOR) — o próprio `main.tex` já anota isso como pendência de fase de submissão.
- **Highlights** (3-5 bullets, obrigatório).
- **Graphical abstract** (obrigatório).
- **CRediT author statement** (contribuição de cada autor).
- **Data Availability Statement** (Elsevier exige depósito de dados/código em repositório, ou
  justificativa formal de por que não).
- Nenhum destes itens tem uma tarefa própria no plano atual — vale criar quando a escrita
  científica estiver consolidada (são mecânicos, não dependem de mais resultados).

## 3. Contexto externo (grounding, não é auto-avaliação do projeto)

Pesquisa feita agora no relatório oficial dos editores do EJOR (via EURO, 2025) e na página de
submissão Elsevier:

- **Taxa de aceitação ~13%** em 2024 (4.424 submissões), editores relatam estar **mais rigorosos**
  nos últimos anos, exigindo mais centralidade do método de OR na tomada de decisão.
- **97% dos artigos aceitos passaram por ≥1 revisão maior** — ou seja, mesmo um artigo forte
  tipicamente NÃO é aceito na primeira rodada; revisão faz parte do processo esperado, não é sinal
  de fraqueza do trabalho.
- **Não há regra codificada** exigindo múltiplos baselines ou teste de significância — são normas
  de comunidade (metaheurísticas/otimização discreta), não requisito formal escrito. Este artigo já
  excede a norma nos dois pontos (2 baselines: PCGLNS + CP-SAT/PCGTSP-BnB; significância com
  bootstrap CI + effect size, não só p-valor).
- **Não perder no benchmark secundário não é, por si, desqualificante** — nenhuma fonte encontrada
  exige vitória em 100% dos testes computacionais; o que costuma pesar é se a contribuição central
  (aqui, a conexão teórica LCPP-PCGTSP-HCPP-RPP + vitória forte e significativa na Frente 1) é
  discutida com honestidade, o que já é a abordagem adotada (Frente 2 enquadrada explicitamente
  como teste de estresse fora do domínio motivador, não como o resultado a se destacar).
- **Limite de página ~30** (texto+figuras+tabelas+referências+apêndices). Estado atual: 21 páginas
  compiladas com 6,5 de 8 seções completas; as 4 subseções + conclusão pendentes devem adicionar
  poucas páginas — dentro do orçamento com folga, mesmo considerando que o template `elsarticle`
  pode alterar a paginação.

(Fontes: relatório dos editores EJOR 2025 via euro-online.org; página EJOR/Guide for Authors em
sciencedirect.com; Martí, Sevaux, Sörensen, "Fifty years of metaheuristics", EJOR 2024.)

## 4. Recomendação

Dado que 3 frentes de otimização computacional consecutivas (restart, operador local search,
performance de engine) não moveram o resultado da Frente 2 além do `v19` já fechado, o
esforço marginal de mais uma rodada de otimização é baixo comparado ao esforço de consolidar a
escrita — que é, hoje, o único bloqueador real e conhecido para um rascunho submissível. Sugestão
de ordem: (1) fechar §7.3-7.6 de `resultados.tex` com os números `v19` definitivos; (2) reescrever
`conclusao.tex` (não só preencher — o ponto sobre a prova pendente está desatualizado); (3)
atualizar o abstract; (4) opcionalmente, Tarefa #88 (`ESC47`) e a decisão sobre Junior et al. 2023
(§7.4); (5) só na fase de submissão propriamente dita: converter para `elsarticle`, Highlights,
graphical abstract, CRediT, Data Availability Statement.
