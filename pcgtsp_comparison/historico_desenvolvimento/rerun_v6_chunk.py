"""
rerun_v6_chunk.py <indice_inicial> <indice_final> <arquivo_saida.csv>
=======================================================================
Tarefa #82: re-execucao das 33 instancias x 5 seeds com os operadores v3
(busca_local_v3.py / ils_perturbacao_v6.py), mesmo orcamento de tempo do v5
(3.0s por componente -- comparacao justa preservada). Grava uma linha por
instancia+seed IMEDIATAMENTE apos cada instancia terminar (nao so' no final
do chunk inteiro) -- licao da Secao 29 do plano, onde um chunk morto por
timeout no meio perdeu TODO o progresso por escrever so' no final.
Verificacao independente em cada run: custo recomputado do zero, violacoes
recontadas via _viol_ciclica, duplicatas/grupos faltando checados -- mesmo
padrao rigoroso usado pra validar o fix da Secao 29.
"""
import sys
import csv
import time
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "pcgtsp_comparison"))
from pathlib import Path
from heuristica_direta_pcgtsp import parse_pcglns, _dist, _viol_ciclica
from ils_perturbacao_v6 import resolver_com_ils_v6

PASTA = (Path(__file__).resolve().parent.parent / "external_tools/pcglns/PCGLNS_PCGTSP")

TODAS = ["ESC07", "ESC12", "ESC25", "ESC47", "ESC63", "ESC78", "br17.10", "br17.12",
         "ft53.1", "ft53.2", "ft53.3", "ft53.4", "ft70.1", "ft70.2", "ft70.3", "ft70.4",
         "kro124p.1", "kro124p.2", "kro124p.3", "kro124p.4", "p43.1", "p43.2", "p43.3", "p43.4",
         "prob.100", "prob.42", "rbg048a", "rbg050c", "rbg109a",
         "ry48p.1", "ry48p.2", "ry48p.3", "ry48p.4"]

ini, fim, saida_path = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
instancias = TODAS[ini:fim]
saida = Path(saida_path)

fieldnames = ["instance", "seed", "fo_ils_v6", "t", "perturb_aceitas", "perturb_tentadas",
              "viol_reportado", "custo_recomputado_indep", "viol_recomputado_indep",
              "dup_grupo", "faltando_grupo", "diff_fo"]

ja_feito = set()
if saida.exists():
    with open(saida) as f:
        for row in csv.DictReader(f):
            ja_feito.add((row["instance"], row["seed"]))

precisa_header = not saida.exists()
with open(saida, "a", newline="") as f:
    w = csv.DictWriter(f, fieldnames=fieldnames)
    if precisa_header:
        w.writeheader()
    for nome in instancias:
        fp = PASTA / f"{nome}.pcglns"
        parsed = parse_pcglns(str(fp))
        for seed in range(5):
            if (nome, str(seed)) in ja_feito:
                continue
            t0 = time.time()
            r = resolver_com_ils_v6(str(fp), time_budget=3.0, seed=seed)
            tour = r["tour"]
            matrix = parsed["matrix"]
            custo_indep = sum(_dist(matrix, tour[i], tour[(i + 1) % len(tour)]) for i in range(len(tour)))
            viol_indep = _viol_ciclica(tour, parsed["city_group"], parsed["pares"], parsed["start_group"])
            grupos_visitados = [parsed["city_group"][c] for c in tour]
            dup = len(grupos_visitados) != len(set(grupos_visitados))
            faltando = len(set(grupos_visitados)) != len(parsed["group_cities"])
            row = {
                "instance": nome, "seed": seed, "fo_ils_v6": r["fo"], "t": r["t"],
                "perturb_aceitas": r["perturbacoes_aceitas"], "perturb_tentadas": r["perturbacoes_tentadas"],
                "viol_reportado": r["viol"], "custo_recomputado_indep": custo_indep,
                "viol_recomputado_indep": viol_indep, "dup_grupo": dup, "faltando_grupo": faltando,
                "diff_fo": abs(r["fo"] - custo_indep),
            }
            w.writerow(row)
            f.flush()
            print(f"{nome:<12} seed={seed}  fo={r['fo']:.1f}  viol={r['viol']}/{viol_indep}  "
                  f"dup={dup}  t={r['t']:.2f}s  (wall={time.time()-t0:.2f}s)", flush=True)
print(f"Chunk [{ini}:{fim}] concluido -> {saida}")
