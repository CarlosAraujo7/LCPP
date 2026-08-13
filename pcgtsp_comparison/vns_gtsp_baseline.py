"""
vns_gtsp_baseline.py
=====================
Segundo baseline empirico para a Frente 2 (PCGTSPLIB), pedido do Carlos apos
descartar BRKGA/GA/Amaro2023 (pesquisa de literatura, nao reaproveitamento
de comparacao legada -- ver plano_pesquisa_reformulacao.md, secao sobre
"outros caminhos mais solidos"). Inspirado no metodo "node routing" de
Zhang, Yao, Liu, Wei & Zhang (2024, Expert Systems with Applications,
"Heuristic approaches for the cutting path problem"): modelo GTSP resolvido
com Variable Neighborhood Search (VNS). Codigo publico dos autores nao
encontrado -- esta e' uma reimplementacao propria, de boa fe, seguindo a
descricao do metodo (GTSP + VNS) e a literatura classica de VNS (Mladenovic
& Hansen), NAO uma copia do codigo ou dos parametros exatos deles.

Independencia metodologica frente a nossa heuristica proposta (importante
para servir como baseline real, nao um re-skin do nosso metodo):
  - Construcao: vizinho mais proximo guloso respeitando precedencia (fila de
    grupos "prontos", i.e. com todos os predecessores em Pi ja' visitados),
    NAO a MST+LCA usada em heuristic_core.py / heuristica_direta_pcgtsp.py.
  - Melhoria: VNS classico com vizinhancas 2-opt / Or-opt / swap sobre a
    ORDEM DE GRUPOS, shake por double-bridge com forca k crescente, NAO o
    Or-opt/2-opt/ILS-double-bridge de ils_perturbacao_v19.py. Os nomes das
    vizinhancas coincidem parcialmente porque sao operadores classicos e
    genericos de roteamento (literatura geral de TSP/GTSP, nao especificos
    deste projeto), mas o laco de busca completo -- criterio de aceitacao,
    escalonamento de k, mecanismo de reinicio -- e' inteiramente proprio
    deste modulo.
  - Avaliacao: dada uma ordem de grupos fixa, a escolha da cidade
    representante de cada grupo e' resolvida de forma EXATA por programacao
    dinamica (caminho minimo em grafo em camadas, uma camada por grupo na
    ordem) -- tecnica classica e generica para GTSP com ordem de cluster
    fixa, mais rigorosa que a escolha gulosa sequencial usada em
    escolher_cidades_e_fo (heuristica_direta_pcgtsp.py), que NAO e'
    reaproveitada aqui.

Reaproveitado (infraestrutura ja' validada nesta sessao, NAO o algoritmo):
  - parse_pcglns, _dist: parsing do .pcglns e distancia direcional.
  - _ordem_e_factivel_ciclica, _viol_ciclica: checagem de factibilidade de
    Pi, corrigida e validada em 06/08/2026 (Secao 28.4 do plano de
    pesquisa) -- reimplementar isso do zero so' reintroduziria risco de
    repetir um bug ja' corrigido, sem ganho de independencia cientifica
    (e' checagem, nao heuristica de busca).
"""
from __future__ import annotations

import random
import sys
import time
from pathlib import Path
from typing import Dict, List, Tuple

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "pcgtsp_comparison"))
from heuristica_direta_pcgtsp import parse_pcglns, _dist, _ordem_e_factivel_ciclica, _viol_ciclica  # noqa: E402

INF = float("inf")


# ===========================================================================
# Avaliacao exata: ordem de grupos fixa -> melhor cidade por grupo (DP)
# ===========================================================================

def _avaliar_ordem(ordem_grupos: List[int], group_cities: Dict[int, List[int]],
                    matrix) -> Tuple[float, List[int]]:
    """DP exata (caminho minimo em grafo em camadas, uma camada por grupo)
    para a melhor escolha de cidade representante por grupo, dada uma ordem
    de grupos FIXA e ciclica (fecha de volta pra cidade inicial escolhida).
    Complexidade O(|C_0| * n * k^2), k = tamanho maximo de grupo -- barato
    para PCGTSPLIB (grupos com ate' ~10 cidades nas 33 instancias)."""
    n = len(ordem_grupos)
    if n == 0:
        return 0.0, []
    if n == 1:
        g0 = ordem_grupos[0]
        return 0.0, [group_cities[g0][0]]

    melhor_fo_global = INF
    melhor_seq_global: List[int] = None

    for c_start in group_cities[ordem_grupos[0]]:
        dp: Dict[int, float] = {c_start: 0.0}
        parent: List[Dict[int, int]] = [{} for _ in range(n)]

        for i in range(1, n):
            grp = ordem_grupos[i]
            novo_dp: Dict[int, float] = {}
            for c in group_cities[grp]:
                melhor_c, melhor_custo = None, INF
                for cprev, custo_prev in dp.items():
                    d = _dist(matrix, cprev, c)
                    if d == INF:
                        continue
                    total = custo_prev + d
                    if total < melhor_custo:
                        melhor_custo, melhor_c = total, cprev
                if melhor_c is not None:
                    novo_dp[c] = melhor_custo
                    parent[i][c] = melhor_c
            dp = novo_dp
            if not dp:
                break

        if not dp:
            continue

        for c_end, custo in dp.items():
            fechar = _dist(matrix, c_end, c_start)
            if fechar == INF:
                continue
            total = custo + fechar
            if total < melhor_fo_global:
                seq = [c_end]
                cur = c_end
                for i in range(n - 1, 0, -1):
                    cur = parent[i][cur]
                    seq.append(cur)
                seq.reverse()
                melhor_fo_global = total
                melhor_seq_global = seq

    if melhor_seq_global is None:
        return _avaliar_ordem_gulosa(ordem_grupos, group_cities, matrix)

    return melhor_fo_global, melhor_seq_global


def _avaliar_ordem_gulosa(ordem_grupos, group_cities, matrix):
    """Fallback raro (matriz muito esparsa e a DP nao encontra caminho
    fechavel algum): escolha gulosa sequencial simples."""
    cidades, atual, fo = [], None, 0.0
    for grp in ordem_grupos:
        cand = group_cities[grp]
        if atual is None:
            esc = cand[0]
        else:
            esc = min(cand, key=lambda c: _dist(matrix, atual, c))
            d = _dist(matrix, atual, esc)
            fo += d if d != INF else 1e12
        cidades.append(esc)
        atual = esc
    if cidades:
        d = _dist(matrix, atual, cidades[0])
        fo += d if d != INF else 1e12
    return fo, cidades


# ===========================================================================
# Construcao: vizinho mais proximo guloso respeitando precedencia
# ===========================================================================

def _construir_inicial(parsed: Dict, rng: random.Random) -> List[int]:
    group_cities = parsed["group_cities"]
    matrix = parsed["matrix"]
    pares = parsed["pares"]
    raiz = parsed["start_group"]
    grupos = list(group_cities.keys())

    preds: Dict[int, set] = {g: set() for g in grupos}
    for pred, suc in pares:
        preds[suc].add(pred)

    visitados: set = {raiz}
    ordem: List[int] = [raiz]
    atual_cidade = group_cities[raiz][0]

    while len(visitados) < len(grupos):
        prontos = [g for g in grupos if g not in visitados and preds[g] <= visitados]
        if not prontos:
            prontos = [g for g in grupos if g not in visitados]

        melhor_g, melhor_c, melhor_d = None, None, INF
        for g in prontos:
            for c in group_cities[g]:
                d = _dist(matrix, atual_cidade, c)
                if d < melhor_d:
                    melhor_d, melhor_g, melhor_c = d, g, c

        if melhor_g is None:
            melhor_g = rng.choice(prontos)
            melhor_c = group_cities[melhor_g][0]

        ordem.append(melhor_g)
        visitados.add(melhor_g)
        atual_cidade = melhor_c

    return ordem


def _reparar_precedencia(ordem: List[int], preds: Dict[int, set], raiz: int) -> List[int]:
    """Repara uma ordem de grupos possivelmente infactivel (produzida por
    shake/vizinhanca) numa ordem SEMPRE factivel, o mais parecida possivel
    com a ordem desejada: extracao topologica estavel, priorizando a cada
    passo o grupo "pronto" (predecessores ja' satisfeitos) que aparece mais
    cedo na ordem desejada. Raiz e' sempre fixada na posicao 0.

    Isto substitui rejeitar-e-tentar-de-novo: em instancias maiores (ex.
    kro124p.1, 100 grupos), sortear uma ordem aleatoria e so' aceitar se
    JA' vier factivel tem taxa de aceitacao baixa demais (a maioria das
    permutacoes de um shake amplo viola alguma das dezenas de pares de
    precedencia), o que faz a busca local nunca sair do otimo da construcao
    inicial. Reparo garante SEMPRE uma vizinha factivel pra avaliar,
    mantendo o VNS produtivo em instancias grandes."""
    posicao_desejada = {g: i for i, g in enumerate(ordem)}
    visitado = {raiz}
    resultado = [raiz]
    restantes = set(ordem) - {raiz}

    while restantes:
        prontos = [g for g in restantes if preds[g] <= visitado]
        if not prontos:
            prontos = list(restantes)
        escolhido = min(prontos, key=lambda g: posicao_desejada[g])
        resultado.append(escolhido)
        visitado.add(escolhido)
        restantes.discard(escolhido)

    return resultado


# ===========================================================================
# Vizinhancas (operam sobre a ORDEM DE GRUPOS; indice 0 = raiz, nunca se
# move, pois a checagem de factibilidade ciclica e' rotacionada pra raiz)
# ===========================================================================

def _viz_2opt(ordem: List[int], rng: random.Random) -> List[int]:
    n = len(ordem)
    if n < 4:
        return ordem[:]
    i, j = sorted(rng.sample(range(1, n), 2))
    return ordem[:i] + ordem[i:j + 1][::-1] + ordem[j + 1:]


def _viz_oropt(ordem: List[int], rng: random.Random, tam: int = 1) -> List[int]:
    n = len(ordem)
    corpo = ordem[1:]
    if len(corpo) < tam + 1:
        return ordem[:]
    i = rng.randrange(0, len(corpo) - tam + 1)
    seg = corpo[i:i + tam]
    resto = corpo[:i] + corpo[i + tam:]
    j = rng.randrange(0, len(resto) + 1)
    novo_corpo = resto[:j] + seg + resto[j:]
    return [ordem[0]] + novo_corpo


def _viz_swap(ordem: List[int], rng: random.Random) -> List[int]:
    n = len(ordem)
    if n < 3:
        return ordem[:]
    i, j = rng.sample(range(1, n), 2)
    nova = ordem[:]
    nova[i], nova[j] = nova[j], nova[i]
    return nova


def _shake_double_bridge(ordem: List[int], rng: random.Random, forca: int) -> List[int]:
    """Perturbacao classica de VNS (Mladenovic & Hansen): `forca` aplicacoes
    sucessivas de um double-bridge (4-opt) sobre a ordem de grupos (raiz
    fixa no indice 0). Para ordens curtas demais para um double-bridge,
    cai pra 2-opt."""
    nova = ordem[:]
    for _ in range(forca):
        n = len(nova)
        if n < 8:
            nova = _viz_2opt(nova, rng)
            continue
        a, b, c = sorted(rng.sample(range(1, n), 3))
        A, B, C, D = nova[1:a], nova[a:b], nova[b:c], nova[c:]
        nova = [nova[0]] + C + B + A + D
    return nova


# ===========================================================================
# VNS principal (basic VNS: shake com forca k crescente + busca local VND
# simplificada entre as 3 vizinhancas + reinicio de k ao melhorar)
# ===========================================================================

def resolver_com_vns(path, time_budget: float = 3.0, seed: int = 0) -> Dict:
    t0 = time.time()
    rng = random.Random(seed)
    parsed = parse_pcglns(path)
    group_cities = parsed["group_cities"]
    matrix = parsed["matrix"]
    pares = parsed["pares"]
    raiz = parsed["start_group"]

    preds: Dict[int, set] = {g: set() for g in group_cities}
    for pred, suc in pares:
        preds[suc].add(pred)

    ordem = _construir_inicial(parsed, rng)
    fo, cidades = _avaliar_ordem(ordem, group_cities, matrix)
    melhor_ordem, melhor_fo, melhor_cidades = ordem, fo, cidades

    K_MAX = 4
    shakes_tentados = 0
    shakes_aceitos = 0
    ls_melhorias = 0
    reparos_efetivos = 0
    vizinhancas = [_viz_2opt, _viz_oropt, _viz_swap]

    while time.time() - t0 < time_budget:
        k = 1
        while k <= K_MAX and time.time() - t0 < time_budget:
            shakes_tentados += 1
            candidata = _shake_double_bridge(melhor_ordem, rng, forca=k)
            if not _ordem_e_factivel_ciclica(candidata, pares, raiz):
                candidata = _reparar_precedencia(candidata, preds, raiz)
                reparos_efetivos += 1

            atual = candidata
            fo_atual, cidades_atual = _avaliar_ordem(atual, group_cities, matrix)
            melhorou_local = True
            while melhorou_local and time.time() - t0 < time_budget:
                melhorou_local = False
                for viz in vizinhancas:
                    cand2 = viz(atual, rng)
                    if not _ordem_e_factivel_ciclica(cand2, pares, raiz):
                        cand2 = _reparar_precedencia(cand2, preds, raiz)
                        reparos_efetivos += 1
                    fo2, cidades2 = _avaliar_ordem(cand2, group_cities, matrix)
                    if fo2 < fo_atual - 1e-9:
                        atual, fo_atual, cidades_atual = cand2, fo2, cidades2
                        ls_melhorias += 1
                        melhorou_local = True

            if fo_atual < melhor_fo - 1e-9:
                melhor_ordem, melhor_fo, melhor_cidades = atual, fo_atual, cidades_atual
                shakes_aceitos += 1
                k = 1
            else:
                k += 1

    t_total = time.time() - t0
    viol = _viol_ciclica(melhor_cidades, parsed["city_group"], pares, raiz)

    return {
        "tour": melhor_cidades,
        "fo": melhor_fo,
        "t": t_total,
        "shakes_tentados": shakes_tentados,
        "shakes_aceitos": shakes_aceitos,
        "ls_melhorias": ls_melhorias,
        "reparos_efetivos": reparos_efetivos,
        "viol": viol,
    }


if __name__ == "__main__":
    for fp in sys.argv[1:]:
        r = resolver_com_vns(fp, time_budget=3.0, seed=0)
        print(f"{Path(fp).name:<20} FO={r['fo']:>12.2f}  viol={r['viol']}  "
              f"shakes={r['shakes_aceitos']}/{r['shakes_tentados']}  ls={r['ls_melhorias']}  "
              f"reparos={r['reparos_efetivos']}  t={r['t']:.2f}s")
