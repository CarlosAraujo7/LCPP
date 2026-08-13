"""
verificar_or_opt_bloco_invertido.py
======================================
Verifica `or_opt_bloco_invertido_uma_rodada_v3` (busca_local_v4.py) contra
uma referencia gerar-e-testar EXAUSTIVA (mesma estrategia de varredura --
passada completa de `i`, melhor `j`/orientacao por posicao, sem break cedo
-- mesmo padrao ja' usado em verificar_or_opt_bloco.py/_k3/_k4). A
referencia testa as DUAS orientacoes em toda posicao `j` SEM usar a janela
[L,R] nem o filtro de "par interno" -- so' testa TODO `j` e valida cada
candidato via a checagem exaustiva canonica `_ordem_e_factivel_ciclica`,
isolando exatamente a pergunta "a janela + o filtro aceitam o mesmo
conjunto de candidatos factiveis que a checagem exaustiva aceitaria?".

Delta computado de forma incremental (soma das arestas que mudam, nao
recalculo O(n) do tour inteiro) so' por velocidade -- isso NAO enfraquece a
verificacao: a formula de delta e' trivialmente correta (soma de arestas
removidas menos soma de arestas inseridas) independente de quantos `j` sao
escaneados; o que esta' sendo testado e' se o CONJUNTO de `j`/orientacoes
aceito pela versao rapida bate com o aceito pela varredura irrestrita, nao
como o custo e' somado.
"""
from pathlib import Path
import sys
import time
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "pcgtsp_comparison"))
import networkx as nx
from heuristica_direta_pcgtsp import (
    parse_pcglns, construir_grafo_grupos, construir_arvore_grupos,
    ordem_de_visita_grupos, _dist, INF, _ordem_e_factivel_ciclica, _viol_ciclica,
)
from dp_selecao_cidade import escolher_cidades_e_fo_dp
from busca_local_v3 import _rotacionar
from busca_local_v4 import or_opt_bloco_invertido_uma_rodada_v3

PASTA = str(Path(__file__).resolve().parent.parent / "external_tools/pcglns/PCGLNS_PCGTSP")


def _custo_interno(seq, cidade_de, matrix):
    """Soma das arestas entre elementos CONSECUTIVOS de `seq`, na ordem
    dada -- NUNCA assumir simetria (a matriz do PCGTSPLIB e' assimetrica,
    confirmado por instrumentacao: dist(5,7)=423 != dist(7,5)=1072 na
    ESC07). Formula independente e "obviamente correta" (soma direta de
    arestas), usada so' pela referencia -- objetivo e' nao repetir o MESMO
    tipo de atalho/bug que a versao rapida possa ter."""
    total = 0.0
    for t in range(len(seq) - 1):
        d = _dist(matrix, cidade_de[seq[t]], cidade_de[seq[t + 1]])
        if d == INF:
            return INF
        total += d
    return total


def or_opt_bloco_invertido_referencia_bruta(ordem, cidade_de, matrix, pares, raiz, tamanho_bloco=2, rodadas=15):
    ordem = _rotacionar(list(ordem), raiz)
    n = len(ordem)
    k = tamanho_bloco
    for _ in range(rodadas):
        melhorou_nesta_passada = False
        for i in range(1, n - k + 1):
            bloco = ordem[i:i + k]
            if raiz in bloco:
                continue
            a = ordem[i - 1]
            b = ordem[(i + k) % n]
            if a in bloco or b in bloco:
                continue
            d_a_b = _dist(matrix, cidade_de[a], cidade_de[b])
            interno_fwd = _custo_interno(bloco, cidade_de, matrix)
            if d_a_b == INF or interno_fwd == INF:
                continue
            # custo TOTAL do trecho afetado ANTES do movimento (a-bloco-b,
            # arestas de fronteira + internas do bloco na orientacao atual)
            custo_remove_total = (_dist(matrix, cidade_de[a], cidade_de[bloco[0]]) + interno_fwd
                                   + _dist(matrix, cidade_de[bloco[-1]], cidade_de[b]))

            sem_bloco = ordem[:i] + ordem[i + k:]
            interno_inv = None if k < 2 else _custo_interno(bloco[::-1], cidade_de, matrix)
            melhor_delta, melhor_cand = 0.0, None
            # varredura INTERCALADA (fwd, inv) por `j`, mesma ordem de
            # avaliacao da versao rapida -- evita diferenca de desempate em
            # deltas EXATAMENTE iguais (mesmo tipo de cuidado ja documentado
            # no projeto: nao confundir diferenca de ESTRATEGIA de busca com
            # bug de corretude, ver docstring de verificar_or_opt_bloco.py).
            for j in range(len(sem_bloco)):
                c = sem_bloco[j]
                d = sem_bloco[(j + 1) % len(sem_bloco)]
                if c in bloco or d in bloco:
                    continue
                d_c_d = _dist(matrix, cidade_de[c], cidade_de[d])
                if d_c_d == INF:
                    continue

                d_c_g0 = _dist(matrix, cidade_de[c], cidade_de[bloco[0]])
                d_gk_d = _dist(matrix, cidade_de[bloco[-1]], cidade_de[d])
                if d_c_g0 != INF and d_gk_d != INF:
                    custo_depois_total = d_a_b + d_c_g0 + interno_fwd + d_gk_d
                    custo_antes_total = custo_remove_total + d_c_d
                    delta = custo_depois_total - custo_antes_total
                    if delta < melhor_delta - 1e-9:
                        candidata = sem_bloco[:j + 1] + bloco + sem_bloco[j + 1:]
                        if candidata != ordem and _ordem_e_factivel_ciclica(candidata, pares, raiz):
                            melhor_delta = delta
                            melhor_cand = candidata

                if k >= 2 and interno_inv != INF:
                    bloco_inv = bloco[::-1]
                    d_c_gk = _dist(matrix, cidade_de[c], cidade_de[bloco_inv[0]])
                    d_g0_d = _dist(matrix, cidade_de[bloco_inv[-1]], cidade_de[d])
                    if d_c_gk != INF and d_g0_d != INF:
                        custo_depois_total_inv = d_a_b + d_c_gk + interno_inv + d_g0_d
                        custo_antes_total = custo_remove_total + d_c_d
                        delta_inv = custo_depois_total_inv - custo_antes_total
                        if delta_inv < melhor_delta - 1e-9:
                            candidata = sem_bloco[:j + 1] + bloco_inv + sem_bloco[j + 1:]
                            if candidata != ordem and _ordem_e_factivel_ciclica(candidata, pares, raiz):
                                melhor_delta = delta_inv
                                melhor_cand = candidata
            if melhor_cand is not None:
                ordem = melhor_cand
                melhorou_nesta_passada = True
        if not melhorou_nesta_passada:
            break
    return ordem


def main(testes=None, tamanhos=(2, 3), rodadas=15):
    TESTES = testes or ["ESC07", "ESC12", "ESC25", "ESC47", "ESC63", "ESC78", "br17.10", "br17.12",
                         "ft53.1", "ft70.1", "kro124p.1", "p43.1", "p43.4",
                         "prob.42", "rbg048a", "ry48p.1"]
    total_discrepancias = 0
    for tamanho_bloco in tamanhos:
        print(f"\n=========== tamanho_bloco={tamanho_bloco} ===========", flush=True)
        discrepancias = 0
        testados = 0
        for nome in TESTES:
            fp = f"{PASTA}/{nome}.pcglns"
            parsed = parse_pcglns(fp)
            G = construir_grafo_grupos(parsed)
            comp = next(iter(nx.connected_components(G)))
            sub = G.subgraph(comp)
            mst = nx.minimum_spanning_tree(sub, weight="weight")
            raiz = parsed["start_group"] if parsed["start_group"] in comp else next(iter(comp))
            arvore = construir_arvore_grupos(mst, raiz)
            pares_comp = [(f, p) for f, p in parsed["pares"] if f in comp and p in comp]
            ordem_inicial = ordem_de_visita_grupos(arvore, raiz, pares_comp)
            matrix = parsed["matrix"]
            n = len(ordem_inicial)
            if n < 6:
                continue
            testados += 1

            cidades, fo0 = escolher_cidades_e_fo_dp(ordem_inicial, parsed)
            cidade_de = dict(zip(ordem_inicial, cidades))

            t0 = time.time()
            o_ref = or_opt_bloco_invertido_referencia_bruta(ordem_inicial, cidade_de, matrix, pares_comp, raiz,
                                                              tamanho_bloco=tamanho_bloco, rodadas=rodadas)
            t_ref = time.time() - t0
            cidades_ref, fo_ref = escolher_cidades_e_fo_dp(o_ref, parsed)
            # BUG DE HARNESS corrigido (nao do operador): _viol_ciclica espera
            # uma lista de CIDADES, nao de GRUPOS -- passar o_ref (grupos)
            # direto produzia contagens de violacao sem sentido (lookup
            # city_group[grupo_id] por coincidencia numerica). Precisa
            # converter pra cidades via escolher_cidades_e_fo_dp primeiro,
            # mesmo padrao ja usado em verificar_or_opt_bloco.py.
            viol_ref = _viol_ciclica(cidades_ref, parsed["city_group"], pares_comp, raiz)

            ordem = list(ordem_inicial)
            t0 = time.time()
            for _ in range(rodadas):
                ordem, m = or_opt_bloco_invertido_uma_rodada_v3(ordem, cidade_de, matrix, pares_comp, 30.0,
                                                                  tamanho_bloco=tamanho_bloco, raiz=raiz)
                if not m:
                    break
            t_fast = time.time() - t0
            cidades_fast, fo_fast = escolher_cidades_e_fo_dp(ordem, parsed)
            viol_fast = _viol_ciclica(cidades_fast, parsed["city_group"], pares_comp, raiz)

            flag = ""
            if abs(fo_fast - fo_ref) > 1e-6:
                flag = "  <<<< DIVERGIU"
                discrepancias += 1
            if viol_ref != 0 or viol_fast != 0:
                flag += f"  <<<< VIOLACAO (ref={viol_ref} fast={viol_fast})"
                discrepancias += 1
            print(f"{nome:<10} n={n:<4} fo_ref={fo_ref:>10.1f} (t={t_ref:.2f}s)  "
                  f"fo_fast={fo_fast:>10.1f} (t={t_fast:.3f}s)  viol_fast={viol_fast}{flag}", flush=True)

        print(f"\nTotal divergencias/violacoes (bloco={tamanho_bloco}): {discrepancias}/{testados}", flush=True)
        total_discrepancias += discrepancias
    return total_discrepancias


if __name__ == "__main__":
    main()
