"""
teto_teorico_50.py
====================
Reproduz para as 50 instancias de instances/original/ (conjunto III) a
mesma metrica de "teto teorico do ganho de busca local" ja usada para as
282 proprias (Secao "Aplicacao as instancias proprias do LCPP",
busca_local.tex): fracao do FO total que e tempo de deslocamento em vazio
(air_time), unico componente sujeito a otimizacao por rearranjo de
topologia/ordem -- o tempo de corte de perimetro e constante por
construcao, independente de ordem ou topologia.

Motivacao (pedido do Carlos): a coluna ganho_pct_vs_baseline de
originais_50_FULL.csv mostra que a busca local forte (MST verdadeira +
edge-swap + ILS) praticamente NAO melhora o FO sobre a construcao
original nas 50 ESICUP (~0,00% em quase todas, ao contrario das 282,
onde ha ganho real e mensuravel). Antes de tratar isso como deficiencia
do metodo, medir se o teto teorico aqui e menor -- mesma logica ja
aplicada as 282 (Secao 62 do plano).

Decomposicao cut/air: identica a heuristic_core.calcular_fo, usando as
mesmas tags do caminho ('c' = corte, resto = deslocamento em vazio).
"""
import sys
import csv
from pathlib import Path

_PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(_PROJECT_ROOT / "src"))
from data.load_instances import load_instance  # noqa: E402
import heuristic_core as hc  # noqa: E402

INSTANCES_DIR = _PROJECT_ROOT / "instances" / "original"
_ORIGINAL_CFG = {
    "root_strategy": "nearest", "child_order": "num_filhos",
    "mst_strategy": "standard", "vertex_strategy": "nearest", "time_limit": 60.0,
}


def decompoe(caminho):
    cut_time = 0.0
    air_time = 0.0
    for seg, tag in caminho:
        if not hasattr(seg, "coords"):
            continue
        coords = list(seg.coords)
        if len(coords) < 2:
            continue
        from scipy.spatial.distance import chebyshev
        d = chebyshev(coords[0], coords[1])
        if tag == "c":
            cut_time += d / hc._V_CUT
        else:
            air_time += d / hc._V_AIR
    return cut_time, air_time


def main():
    packing = sorted((INSTANCES_DIR / "packing").glob("*.txt"))
    separated = sorted((INSTANCES_DIR / "separated").glob("*.txt"))
    todas = [(fp, "packing") for fp in packing] + [(fp, "separated") for fp in separated]
    assert len(todas) == 50

    linhas = []
    for fp, rep in todas:
        nome = fp.stem
        _, layout_original = load_instance(fp)
        baseline = hc.run_heuristic(list(layout_original), _ORIGINAL_CFG)
        cut_time, air_time = decompoe(baseline["caminho"])
        total = cut_time + air_time
        frac_air_pct = 100.0 * air_time / total if total else 0.0
        diff = abs(total - baseline["fo_total"])
        linhas.append({
            "instance": nome, "representacao": rep, "n_polygons": len(baseline.get("posicoes", []) or []),
            "cut_time": cut_time, "air_time": air_time, "total": total,
            "frac_air_pct": frac_air_pct, "diff_fo_check": diff,
        })
        print(f"{rep:<10} {nome:<35} frac_air={frac_air_pct:6.3f}%  "
              f"(cut={cut_time:8.3f} air={air_time:8.3f} total={total:8.3f} "
              f"fo_baseline={baseline['fo_total']:8.3f} diff={diff:.2e})")

    out = Path("teto_teorico_50.csv")
    with open(out, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(linhas[0].keys()))
        w.writeheader()
        w.writerows(linhas)

    fracs = [r["frac_air_pct"] for r in linhas]
    fracs_sorted = sorted(fracs)
    n = len(fracs_sorted)
    mediana = fracs_sorted[n // 2] if n % 2 else (fracs_sorted[n // 2 - 1] + fracs_sorted[n // 2]) / 2
    print(f"\nmedia={sum(fracs)/n:.4f}%  mediana={mediana:.4f}%  min={min(fracs):.4f}%  max={max(fracs):.4f}%")
    print(f"Salvo em {out}")


if __name__ == "__main__":
    main()
