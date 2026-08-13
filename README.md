# LCPP — Laser Cutting Path Planning Problem

Código, instâncias e artigo referentes ao trabalho que formula o planejamento de trajetória de corte a laser (LCPP) como uma especialização geométrica do *Precedence-Constrained Generalized Traveling Salesman Problem* (PCGTSP), na interseção com o *Hierarchical Chinese Postman Problem* (HCPP). O método proposto combina decomposição espacial, um grafo de proximidade orientado por menor ancestral comum (LCA) e busca local pós-construtiva, avaliado contra o PCGLNS (Smith & Imeson, 2017) e um VNS reimplementado fielmente a partir de Zhang et al. (2024).

O artigo completo está em `paper/latex/main.pdf` (fonte em `paper/latex/`).

## Estrutura do repositório

```
src/                    Biblioteca central do algoritmo (única, sem geometria e com geometria)
  heuristic_core.py        núcleo genérico (grafos, LCA, sem dependência de Shapely)
  busca_local_arvore.py    busca local sobre a árvore de roteamento
  geometry.py, graph_routing.py, local_search_tree.py, quadtree.py, timer.py
  main.py                  ponto de entrada para rodar a heurística sobre um layout geométrico
  data/load_instances.py   carregamento das instâncias (generated/ e original/)

pcgtsp_comparison/      Pipeline de comparação empírica (o que gera os números do artigo)
  converter.py, heuristica_direta_pcgtsp.py   heurística aplicada direto a instâncias PCGTSP abstratas
  comparacao_tres_vias.py, run_comparison.py  comparação heurística vs. PCGLNS vs. VNS
  ils_perturbacao_v19.py                      versão final do ILS (double-bridge + Or-opt + 2-opt adaptativos)
  vns_zhang_fiel.py, vns_gtsp_baseline.py      segundo baseline (VNS fiel a Zhang et al. 2024)
  agregar_tudo.py                             agrega tudo em completo_por_instancia_{282,50,33,6zhang}.csv
  gerar_apendices.py                          gera os apêndices LaTeX do artigo a partir desses CSVs
  significancia_estatistica.py                testes de Wilcoxon, bootstrap CI, correlação de Spearman
  historico_desenvolvimento/                  ~20 scripts de diagnóstico e as versões anteriores do ILS
                                               (v5-v18, v20-v23) mantidas como registro do processo de
                                               tuning; não fazem parte do caminho de reprodução dos
                                               resultados finais (esse é o v19)

instances/
  generated/              282 instâncias sintéticas próprias (conjunto I)
  original/                50 instâncias da literatura de nesting, packing/ e separated/ (conjunto II)
  zhang2024/                6 instâncias de Zhang et al. (2024), convertidas de .pack
  verificar_proveniencia_esicup.py   checagem pontual de que original/ bate com a fonte ESICUP bruta
                                      (não faz parte do pipeline de reprodução; a fonte bruta em si
                                      não está neste repositório, ver nota abaixo)

external_tools/pcglns/   PCGLNS (Smith & Imeson, 2017), incluindo PCGTSPLIB (33 instâncias reais,
                          conjunto III) — solver em Julia usado como algoritmo de referência

paper/latex/              fonte do artigo (elsarticle, EJOR) e o PDF compilado
ablation_study/           estudo de ablação anterior à reformulação atual (referenciado no artigo
                          como amaro2025zenodo), mantido para rastreabilidade
docs/historico/           relatórios e anotações intermediárias do desenvolvimento
```

## Requisitos

Python 3.10+ com as dependências em `requirements.txt` (`pip install -r requirements.txt`). O algoritmo de referência PCGLNS roda em Julia — ver `external_tools/pcglns/README.md` para instalação (o `Project.toml` já está incluído).

## Reproduzindo os resultados

1. **Heurística proposta vs. PCGLNS nas instâncias geométricas** (conjuntos I e II): `pcgtsp_comparison/comparacao_tres_vias.py`, que usa `converter.py` para gerar o formato `.pcgtsp` e `run_comparison.py` para invocar o PCGLNS.
2. **Heurística vs. PCGLNS vs. VNS no PCGTSPLIB abstrato** (conjunto III): `pcgtsp_comparison/heuristica_direta_pcgtsp.py` roda a heurística direto sobre os arquivos `.pcgtsp` de `external_tools/pcglns/PCGTSPLIB/`; `ils_perturbacao_v19.py` é a busca local iterada usada nesse conjunto; `vns_zhang_fiel.py` é o segundo baseline.
   Os scripts `rerun_*_chunk.py` paralelizam essas execuções por faixa de instâncias (`python rerun_v19_perf_chunk.py <inicio> <fim> <saida.csv>`).
3. **Agregação**: `python agregar_tudo.py` (sem argumentos, lê os CSVs brutos de cada frente e escreve `completo_por_instancia_{282,50,33,6zhang}.csv` e as estatísticas agregadas).
4. **Apêndices do artigo**: `python gerar_apendices.py` gera `paper/latex/sections/apendice_{282,33,50}.tex` a partir dos CSVs agregados.
5. **Significância estatística**: `python significancia_estatistica.py`.

Cada script tem um docstring no cabeçalho com mais detalhes sobre o que faz e por quê.

## Sobre os três conjuntos de instâncias

O artigo avalia o método em três conjuntos de proveniência distinta: (I) 282 instâncias sintéticas próprias (`instances/generated/`), (II) 50 instâncias da literatura de nesting/packing (`instances/original/`, ESICUP e adaptações), e (III) 33 instâncias reais do PCGTSPLIB (`external_tools/pcglns/PCGTSPLIB/`), não-métricas e sem origem geométrica — usadas para testar a generalização do mecanismo de precedência fora do domínio motivador. Seis instâncias adicionais de Zhang et al. (2024) (`instances/zhang2024/`) servem de checagem cruzada extra.

As bibliotecas brutas de onde o conjunto II foi originalmente curado (ESICUP completo, GTSP-LIB, GTSP+-LIB) não estão neste repositório — são ~300 MB e, na maior parte, formatos incompatíveis com a precedência do PCGTSP (ver `docs/historico/LEIA-ME.md` para as fontes originais, caso precise recurar).

## Citação

BibTeX/DOI a inserir após a publicação. Ver `paper/latex/main.tex` (seção `Data and Code Availability`) para o link deste repositório a ser preenchido na submissão.

## Licença

A definir.
