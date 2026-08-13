"""
rerun_chunk.py <indice_inicial> <indice_final> <arquivo_saida.csv>
=====================================================================
Re-execucao da Frente 2 (5 seeds x instancias[inicio:fim]) com o fix da
checagem de precedencia ciclica (Secao 28.4/29 do plano). Roda em chunks
pra caber no limite de 45s por chamada de bash.
"""
import sys
import csv
import time
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "pcgtsp_comparison"))
from pathlib import Path
from heuristica_direta_pcgtsp import parse_pcglns, _dist, _viol_ciclica
from ils_perturbacao_v5 import resolver_com_ils_v5

PASTA = (Path(__file__).resolve().parent.parent / "external_tools/pcglns/PCGLNS_PCGTSP")

TODAS = ["ESC07", "ESC12", "ESC25", "ESC47", "ESC63", "ESC78", "br17.10", "br17.12",
         "ft53.1", "ft53.2", "ft53.3", "ft53.4", "ft70.1", "ft70.2", "ft70.3", "ft70.4",
         "kro124p.1", "kro124p.2", "kro124p.3", "kro124p.4", "p43.1", "p43.2", "p43.3", "p43.4",
         "prob.100", "prob.42", "rbg048a", "rbg050c", "rbg109a",
         "ry48p.1", "ry48p.2", "ry48p.3", "ry48p.4"]

ini, fim, saida = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
instancias = TODAS[ini:fim]

rows = []
for nome in instancias:
    fp = PASTA / f"{nome}.pcglns"
    parsed = parse_pcglns(str(fp))
    for seed in range(5):
        t0 = time.time()
        r = resolver_com_ils_v5(str(fp), time_budget=3.0, seed=seed)
        tour = r["tour"]
        matrix = parsed["matrix"]
        custo_indep = sum(_dist(matrix, tour[i], tour[(i + 1) % len(tour)]) for i in range(len(tour)))
        viol_indep = _viol_ciclica(tour, parsed["city_group"], parsed["pares"], parsed["start_group"])
        grupos_visitados = [parsed["city_group"][c] for c in tour]
        dup = len(grupos_visitados) != len(set(grupos_visitados))
        faltando = len(set(grupos_visitados)) != len(parsed["group_cities"])
        rows.append({
            "instance": nome, "seed": seed, "fo_ils": r["fo"], "t": r["t"],
            "perturb_aceitas": r["perturbacoes_aceitas"], "perturb_tentadas": r["perturbacoes_tentadas"],
            "viol_reportado": r["viol"], "custo_recomputado_indep": custo_indep,
            "viol_recomputado_indep": viol_indep, "dup_grupo": dup, "faltando_grupo": faltando,
            "diff_fo": abs(r["fo"] - custo_indep),
        })
        print(f"{nome:<12} seed={seed}  fo={r['fo']:.1f}  viol={r['viol']}/{viol_indep}  "
              f"dup={dup}  t={r['t']:.2f}s  (wall={time.time()-t0:.2f}s)", flush=True)

with open(saida, "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    w.writeheader()
    w.writerows(rows)
print(f"Salvo {len(rows)} linhas em {saida}")
