"""
medir_ganho_perf2.py
======================
Tarefa #129: mede o ganho REAL (n_kicks, fo_forte, tempo) da segunda
otimizacao (caminho rapido em coordenadas cruas, `_perf2`) nas 9
instancia-representacoes do conjunto de 50 que exercitam o mecanismo de
precedencia por LCA (as unicas onde qualquer uma das duas otimizacoes pode,
em principio, ter efeito). Monkey-patch em tempo de execucao (NAO edita
busca_local_arvore.py): substitui a referencia que `fabricar_avaliador` usa
(`hc.cortar_arvore_hibrida_precedencia_v2_perf`) pela nova `_perf2`, roda
`busca_local_forte` com os MESMOS parametros usados para gerar
originais_50_FULL.csv (time_limit=3.0, seed=0), e imprime o resultado para
comparacao direta com os valores ja publicados (gerados com `_perf`,
otimizacao adotada na Tarefa #128).
"""
from __future__ import annotations

import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "pcgtsp_comparison"))
_PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(_PROJECT_ROOT / "src"))
from data.load_instances import load_instance  # noqa: E402
import heuristic_core as hc  # noqa: E402
import busca_local_arvore as bla  # noqa: E402
from run_comparison import _detect_precedence_positions  # noqa: E402

# monkey-patch: fabricar_avaliador chama hc.cortar_arvore_hibrida_precedencia_v2_perf
# por atributo (late-binding) -- redirecionar aqui e suficiente, sem tocar o arquivo.
hc.cortar_arvore_hibrida_precedencia_v2_perf = hc.cortar_arvore_hibrida_precedencia_v2_perf2

INSTANCES_DIR = _PROJECT_ROOT / "instances" / "original"
TIME_BUDGET_FORTE = 3.0

ALVOS = [
    ("packing", "blaz2"), ("packing", "blaz3"), ("packing", "dighe1"),
    ("packing", "dighe2"), ("packing", "instance_artificial_01_26pol_hole"),
    ("packing", "shapes2"), ("packing", "trousers"),
    ("separated", "instance_01_16pol"), ("separated", "instance_artificial_01_26pol_hole"),
]

print(f"{'representacao':<12} {'instancia':<38} {'n_kicks_DEPOIS':<16} {'fo_forte_DEPOIS':<18} tempo")
for representacao, nome in ALVOS:
    fp = INSTANCES_DIR / representacao / f"{nome}.txt"
    _, layout_original = load_instance(fp)
    positions = hc.clusterizar_quadtree(hc.resolver_intersecoes(hc.tratar_furos(list(layout_original))))
    pares_pi = _detect_precedence_positions(positions)
    G_full_raiz = hc._build_full_graph(positions)
    raiz = hc.escolher_raiz_nearest(G_full_raiz, positions)

    t0 = time.time()
    forte = bla.busca_local_forte(positions, raiz, pares_pi, time_limit=TIME_BUDGET_FORTE, seed=0)
    t_forte = time.time() - t0

    n_kicks = forte["meta"]["n_kicks"]
    fo_forte = forte["fo_total"]
    fo_recompute = hc.calcular_fo(forte["caminho"])
    diff = abs(fo_recompute - fo_forte)
    print(f"{representacao:<12} {nome:<38} {n_kicks:<16} {fo_forte:<18.4f} {t_forte:.2f}s  (diff_fo_recompute={diff:.2e})")
