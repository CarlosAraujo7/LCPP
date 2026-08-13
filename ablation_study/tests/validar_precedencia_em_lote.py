"""
validar_precedencia_em_lote.py
================================
Roda enforce_precedence=True numa lista/glob de instâncias e verifica, de
forma independente (não confiando em contadores internos), se a precedência
Π (furo antes do contorno externo) é respeitada.

Uso:
    python3 validar_precedencia_em_lote.py "instances/generated/art_*_hole_*.txt"

Resultado já obtido (ver paper/plano_pesquisa_reformulacao.md, Seção 13):
653 pares Π verificados nas 50 instâncias hole de generated/, 5 violações
residuais, todas em arquivos `_pack` (0 em todos os `_sep` -- ver a nota
sobre ambiguidade de aresta compartilhada em instances/CATALOGO.md).
"""
import sys
import glob
import time
from pathlib import Path

_HERE = Path(__file__).resolve()
_PROJECT_ROOT = _HERE.parents[2]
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
    viol, checados = 0, 0
    for furo, pai in pares:
        if furo not in ultimo or pai not in primeiro:
            continue
        checados += 1
        if ultimo[furo] >= primeiro[pai]:
            viol += 1
    return checados, viol


def main():
    total_pares, total_viol = 0, 0
    falhas = []
    t0 = time.time()

    files = []
    for pattern in sys.argv[1:]:
        matches = glob.glob(str(_PROJECT_ROOT / pattern) if not pattern.startswith("/") else pattern)
        files.extend(matches)
    files = sorted(files)

    for fp in files:
        name, layout = load_instance(fp)
        positions = hc.clusterizar_quadtree(hc.resolver_intersecoes(hc.tratar_furos(list(layout))))
        pares = hc._detectar_precedencia(positions)
        if not pares:
            continue
        cfg = {**hc._DEFAULT_CONFIG, "enforce_precedence": True, "time_limit": 30.0}
        r = hc.run_heuristic(list(layout), cfg)
        chk, viol = contar_violacoes(r["caminho"], positions, pares)
        total_pares += chk
        total_viol += viol
        if viol > 0:
            falhas.append((Path(fp).name, chk, viol))
        print(f"{Path(fp).name:<30} pares={chk:>3}  violacoes={viol:>3}  FO={r['fo_total']:.2f}")

    print(f"\n=== RESUMO ({len(files)} arquivos, {time.time()-t0:.1f}s) ===")
    print(f"Total pares verificados: {total_pares}")
    print(f"Total violacoes: {total_viol}")
    if falhas:
        print("FALHAS:", falhas)
    else:
        print("=> ZERO violacoes em todos os arquivos testados.")


if __name__ == "__main__":
    main()
