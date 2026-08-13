# external_tools/ — solvers de terceiros para a comparação LCPP↔PCGTSP

Ferramentas de terceiros clonadas em 29/07/2026 para a comparação externa
descrita em `paper/plano_pesquisa_reformulacao.md` (Seções 4, 5 e 10). Não são
código nosso — mantidos aqui como dependência de execução, não como
contribuição do projeto.

## `pcglns/` — heurístico PCGLNS (Kuryavtsev & Khachay)

Fonte: https://github.com/AndreiKud/PCGLNS (clone completo feito, só o
essencial foi copiado para cá — ver "O que foi deixado de fora" abaixo).
Julia, zero dependências externas (`Project.toml` só declara stdlib `Random`).

**Requer Julia 1.6** (a versão default do instalador, 1.12, trava com
`GC error (probable corruption)` — incompatibilidade genuína com este código,
confirmado nesta sessão). Instalar com `juliaup add 1.6`, executar com
`julia +1.6 --check-bounds=no runPCGLNS.jl <instancia.pcglns> -max_time=N -output=<arquivo>`.

`PCGTSPLIB/` e `PCGLNS_PCGTSP/` contêm um **subconjunto de 33 das 39 instâncias**
da PCGTSPLIB real (Salman, Ekstedt & Damaschke 2020) — família ESC*, br17,
ft53, ft70, p43, prob.42/100, kro124p, rbg048a/050c/109a, ry48p. Formato
`.pcgtsp` = legível/original; `.pcglns` = já convertido para o formato de
entrada do solver (é o que se usa para rodar).

**O que foi deixado de fora (deliberado, para não inchar o OneDrive):**
- `rbg150a` em diante (5 instâncias) — cada uma sozinha ia de 4 a 21 MB
  (matrizes de distância completas para centenas/milhares de cidades).
- `GTSPLIB/`, `SOPLIB/`, `SOPLIB_BIG/`, `PCGLNS_SOP/`, `PCGLNS_SOP_BIG/` — as
  bibliotecas TSP/GTSP/SOP genéricas de onde a PCGTSPLIB foi derivada; não
  usadas diretamente na comparação, ~140 MB ao todo.

Se precisar de alguma dessas depois: `git clone --depth 1
https://github.com/AndreiKud/PCGLNS.git` reobtém tudo.

## `bnc/` — branch-and-cut exato para PCGTSP (Khachay et al., EJOR 2023)

Fonte: https://github.com/EnsignDaniels/BnC. Três formulações compactas
(`Release/src_MTZ`, `Release/src_MTZ-DL`, `Release/src_SARIN`), todas em
Python, mas **dependentes do Gurobi** (`gurobipy`) — solver comercial, precisa
de licença. Não testado nesta sessão (sem licença Gurobi disponível no
sandbox). Mantido como referência/leitura — é o código do próprio artigo que
citamos (Khachay et al. 2023) para o lado "exato" da comparação.

**Achado relevante para a decisão Python×Julia** (ver plano, Seção 10):
`Release/src_MTZ/heuristicHelper.py` chama o PCGLNS via
`subprocess.run(["julia", "runPCGLNS.jl", ...])` e lê o resultado como texto
puro — os próprios autores não reimplementam o heurístico entre linguagens,
só fazem a ponte. É o padrão que estamos seguindo.

A pasta `PCGTSPLIB/` original do BnC (mesmas 39 instâncias, também já no
formato `.pcglns`) não foi copiada por ser redundante com `pcglns/PCGLNS_PCGTSP/`.
