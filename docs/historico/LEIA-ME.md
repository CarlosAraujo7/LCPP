# Benchmark Instances — Zhang et al. (2024)
## "Heuristic approaches for the cutting path problem", ESWA 237, 121567

---

## ✅ Baixados (prontos para uso)

### Set 1 — ESICUP Strip Packing Irregular
**Pasta:** `Set1_ESICUP/`

| Dataset | Arquivo | Fonte |
|---------|---------|-------|
| ALBANO | ALBANO.zip | GitHub OR-Datasets |
| BALDACCI | BALDACCI.zip | GitHub OR-Datasets |
| BLAZ (Blaz2_s) | BLAZ.zip | GitHub OR-Datasets |
| DAGLI | DAGLI.zip | GitHub OR-Datasets |
| FU | FU.zip | GitHub OR-Datasets |
| JAKOBS (1 e 2) | JAKOBS.zip | GitHub OR-Datasets |
| MAO | MAO.zip | GitHub OR-Datasets |
| MARQUES | MARQUES.zip | GitHub OR-Datasets |
| SHAPES (0,1,2) | SHAPES.zip | GitHub OR-Datasets |
| SHIRTS | SHIRTS.zip | GitHub OR-Datasets |
| SWIM | SWIM.zip | GitHub OR-Datasets |
| TROUSERS | TROUSERS.zip | GitHub OR-Datasets |
| DIGHE (1, 2) | dighe/ | GitHub JeroenGar/datasets |
| POLY (1a–5b) | poly/ | GitHub JeroenGar/datasets |

**Fonte GitHub:** https://github.com/ESICUP/datasets/tree/main/2d_irregular

### GTSP-LIB (88 instâncias)
**Pasta:** `GTSP_LIB/`
- `InstancesText.zip` — todas as 88 instâncias em texto
- `InstancesTSPLIBFormat.zip` — formato TSPLIB (88 instâncias descompactadas em `TSPLIB_format/`)
- `SolutionsText.zip` — melhores soluções conhecidas
- **Fonte:** https://people.cs.nott.ac.uk/pszdk/gtsp.html

### GTSP+-LIB (50 instâncias)
**Pasta:** `GTSPPLUS_LIB/gtsp+_lib/`
- **Fonte:** https://ece.uwaterloo.ca/~sl2smith/GLNS/

---

### Código Zhang et al. 2024 + 6 instâncias de teste
**Pasta:** `Code_Zhang2024/`

Capsule do Code Ocean (`capsule-0219154`, DOI: `10.24433/co.3543521.v1`):
- Código-fonte Java do algoritmo VNS (Data, EulerCircuit, Individual, Insertion, Main, Point, ReadFile, Shaking, VND, VNSA)
- 6 instâncias de teste em formato `.pack`: `blaz2_s`, `dighe1`, `dighe1_s`, `dighe2`, `fu`, `poly1a`
- `REPRODUCING.md` com instruções Docker para reprodução dos experimentos

---

## ❌ Indisponível / Descartado

### Set 3 — Burke Holes (10 instâncias com buracos)
Instâncias: `Profiles2_0`, `Profiles2_1`, `Profiles2_2`, `Profiles6_0..2`, `Profiles9_0..3`

**Site ESICUP (fe.up.pt) fora do ar** — "Utilizador não existente, ou erro na página web".
Estas instâncias usam arcos circulares e não estão em nenhum repositório GitHub público (o conversor do JeroenGar/datasets não suporta arcos).
**Não há como obtê-las automaticamente. Alternativa: contatar os autores de Burke et al.**

### Set 2 — Guangdong Competition (6 instâncias)
**Descartado por decisão do usuário.** Instâncias de competição industrial não públicas.

### Set 4 — Silva et al. 2019 ECP (80 instâncias)
O capsule do Code Ocean (baixado e inspecionado) **contém apenas o código Java + 6 arquivos de teste**. As 80 instâncias ECP/ARM do paper de Silva et al. (2019) não estão incluídas no capsule público.

**Alternativa: contatar autores** — liuqiang@gdut.edu.cn (co-autor do Zhang 2024)

---

## Resumo rápido

| Conjunto | Status | Qtd |
|----------|--------|-----|
| ESICUP (sem holes) | ✅ Baixado | 14 datasets |
| GTSP-LIB | ✅ Baixado | 88 instâncias |
| GTSP+-LIB | ✅ Baixado | 50 instâncias |
| Código Zhang 2024 + testes | ✅ Baixado | código + 6 .pack |
| Burke holes (Profiles) | ❌ Site ESICUP fora do ar | 10 instâncias |
| Guangdong competition | ❌ Descartado | 6 instâncias |
| Silva 2019 ECP (completo) | ❌ Não está no capsule público | 80 instâncias |
