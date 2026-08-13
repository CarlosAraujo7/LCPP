"""
recomputar_antes_valido.py
=============================
Corrige um problema encontrado na revisao do artigo: a coluna "fo_baseline"
de rerun_frente1_282_FINAL.csv usa _ORIGINAL_CFG (enforce_precedence=False,
o "comportamento ORIGINAL" mantido intacto para comparacao side-by-side em
heuristic_core.py), que NAO GARANTE Pi. Para a categoria hole (unica com
pares de precedencia > 0), isso significa que o "antes" daquele CSV pode ser
uma solucao inviavel (mais barata do que deveria) e portanto nao serve como
base de comparacao contra o PCGLNS na tabela de ablacao "antes vs depois"
(tab:busca-local-lcpp, busca_local.tex) -- so o TOTAL e as categorias sem
precedencia batem por coincidencia (Pi vazio => enforce_precedence nao muda
nada).

Este script recalcula o "antes" correto: construcao original, SEM busca
local forte, mas COM precedencia garantida (enforce_precedence=True,
precedence_strategy='hybrid' -- cortar_arvore_hibrida_precedencia_v2, o
mesmo mecanismo LCA usado no lado "depois"), para as 282 instancias. Emparelha
com fo_pcglns e fo_forte ja verificados em rerun_frente1_282_FINAL.csv (nao
precisa rodar PCGLNS de novo).

Uso: python3 recomputar_antes_valido.py <ini> <fim> <saida.csv>
"""
from __future__ import annotations

import sys
import csv
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "pcgtsp_comparison"))
_PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(_PROJECT_ROOT / "src"))
from data.load_instances import load_instance  # noqa: E402
import heuristic_core as hc  # noqa: E402

GEN_DIR = _PROJECT_ROOT / "instances" / "generated"
REF_CSV = _PROJECT_ROOT / "pcgtsp_comparison" / "rerun_frente1_282_FINAL.csv"

_VALID_CFG = {
    "root_strategy": "nearest", "child_order": "num_filhos",
    "mst_strategy": "standard", "vertex_strategy": "nearest", "time_limit": 60.0,
    "enforce_precedence": True, "precedence_strategy": "hybrid",
}

FIELDNAMES = ["instance", "categoria", "n_polygons", "n_pares_pi",
              "fo_baseline_valido", "t_baseline_valido",
              "fo_forte", "fo_pcglns", "delta_antes_pct", "delta_depois_pct", "erro"]


def _categoria(nome: str) -> str:
    if nome.startswith("art_") and nome.endswith(("_pack", "_sep")):
        if "hole" in nome:
            return "hole"
        # 'regular'/'irregular' distinguidos no CSV de referencia; herdamos de la
        return "art_regular_ou_irregular"
    return "esicup_nomeada"


def main():
    ini, fim, saida_path = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]

    ref = {}
    with open(REF_CSV) as f:
        for row in csv.DictReader(f):
            ref[row["instance"]] = row

    todas = sorted(GEN_DIR.glob("*.txt"))
    lote = todas[ini:fim]

    saida = Path(saida_path)
    ja_feito = set()
    if saida.exists():
        with open(saida) as f:
            for row in csv.DictReader(f):
                ja_feito.add(row["instance"])

    precisa_header = not saida.exists()
    with open(saida, "a", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDNAMES)
        if precisa_header:
            w.writeheader()
        for fp in lote:
            nome = fp.stem
            if nome in ja_feito:
                continue
            row = {"instance": nome, "erro": ""}
            try:
                r = ref.get(nome)
                if r is None:
                    raise RuntimeError("instancia nao encontrada no CSV de referencia")
                row["categoria"] = r.get("categoria", "")
                row["n_polygons"] = r.get("n_polygons", "")
                row["n_pares_pi"] = r.get("n_pares_pi", "")
                row["fo_forte"] = r.get("fo_forte", "")
                row["fo_pcglns"] = r.get("fo_pcglns", "")

                _, layout_original = load_instance(fp)
                t0 = time.time()
                baseline = hc.run_heuristic(list(layout_original), _VALID_CFG)
                t_baseline = time.time() - t0
                fo_baseline_valido = baseline["fo_total"]
                row["fo_baseline_valido"] = fo_baseline_valido
                row["t_baseline_valido"] = round(t_baseline, 3)

                fo_pcglns = float(r["fo_pcglns"]) if r.get("fo_pcglns") not in (None, "") else None
                fo_forte = float(r["fo_forte"]) if r.get("fo_forte") not in (None, "") else None
                if fo_pcglns:
                    row["delta_antes_pct"] = 100.0 * (fo_baseline_valido - fo_pcglns) / fo_pcglns
                    row["delta_depois_pct"] = 100.0 * (fo_forte - fo_pcglns) / fo_pcglns if fo_forte else ""
                else:
                    row["delta_antes_pct"] = ""
                    row["delta_depois_pct"] = ""
            except Exception as e:
                row["erro"] = str(e)
                for k in FIELDNAMES:
                    row.setdefault(k, "")
            w.writerow(row)
            f.flush()
            print(f"{nome:<35} fo_baseline_valido={row.get('fo_baseline_valido')!r} "
                  f"delta_antes={row.get('delta_antes_pct')!r} erro={row.get('erro')!r}", flush=True)
    print(f"Lote [{ini}:{fim}] concluido -> {saida}")


if __name__ == "__main__":
    main()
