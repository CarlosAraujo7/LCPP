"""
testar_correcao_precedencia.py
===============================
Compara original (enforce_precedence=False) vs corrigido (True) na mesma
instância: FO, tempo, e violações de precedência reais (checadas de forma
independente, sem confiar em nenhum contador interno da heurística).

Uso:
    python3 testar_correcao_precedencia.py instances/generated/art_1_hole_sep.txt [outro.txt ...]

Ver paper/plano_pesquisa_reformulacao.md, Seção 13, para o achado completo.
"""
import sys
import time
from pathlib import Path

_HERE = Path(__file__).resolve()
_PROJECT_ROOT = _HERE.parents[2]  # ablation_study/tests/ -> raiz do projeto
sys.path.insert(0, str(_PROJECT_ROOT / "src"))
from data.load_instances import load_instance  # noqa: E402
import heuristic_core as hc  # noqa: E402


def _seg_key(a, b):
    a = tuple(round(v, 6) for v in a)
    b = tuple(round(v, 6) for v in b)
    return (min(a, b), max(a, b))


def find_owner(seg, positions):
    k = _seg_key(seg.coords[0], seg.coords[1])
    for idx, pol in enumerate(positions):
        coords = list(pol.exterior.coords)
        for i in range(len(coords) - 1):
            if _seg_key(coords[i], coords[i + 1]) == k:
                return idx
    return None


def contar_violacoes(caminho, positions, pares):
    primeiro, ultimo = {}, {}
    for pos_idx, (seg, tag) in enumerate(caminho):
        if tag != "c":
            continue
        owner = find_owner(seg, positions)
        if owner is not None:
            primeiro.setdefault(owner, pos_idx)
            ultimo[owner] = pos_idx
    viol = 0
    checados = 0
    for furo, pai in pares:
        if furo not in ultimo or pai not in primeiro:
            continue
        checados += 1
        if ultimo[furo] >= primeiro[pai]:
            viol += 1
    return checados, viol


def testar(fp):
    name, layout = load_instance(fp)
    positions = hc.clusterizar_quadtree(hc.resolver_intersecoes(hc.tratar_furos(list(layout))))
    pares = hc._detectar_precedencia(positions)

    cfg_original = {**hc._DEFAULT_CONFIG, "enforce_precedence": False, "time_limit": 60.0}
    cfg_corrigido = {**hc._DEFAULT_CONFIG, "enforce_precedence": True, "time_limit": 60.0}

    t0 = time.time()
    r_orig = hc.run_heuristic(list(layout), cfg_original)
    t_orig = time.time() - t0

    t0 = time.time()
    r_fix = hc.run_heuristic(list(layout), cfg_corrigido)
    t_fix = time.time() - t0

    checados_o, viol_o = contar_violacoes(r_orig["caminho"], positions, pares)
    checados_f, viol_f = contar_violacoes(r_fix["caminho"], positions, pares)

    fo_o, fo_f = r_orig["fo_total"], r_fix["fo_total"]
    delta_pct = 100.0 * (fo_f - fo_o) / fo_o if fo_o else float("nan")

    print(f"{Path(fp).name:<45} pares={len(pares):>3}  "
          f"FO_original={fo_o:>10.4f} (viol {viol_o}/{checados_o})  "
          f"FO_corrigido={fo_f:>10.4f} (viol {viol_f}/{checados_f})  "
          f"delta={delta_pct:+6.2f}%  t_o={t_orig:.2f}s t_f={t_fix:.2f}s")


if __name__ == "__main__":
    for fp in sys.argv[1:]:
        testar(str(_PROJECT_ROOT / fp) if not fp.startswith("/") else fp)
