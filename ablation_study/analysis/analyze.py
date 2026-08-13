"""
analyze.py  –  Analise comparativa completa dos experimentos.
Gera graficos PNG + relatorio Excel detalhado.
"""
from __future__ import annotations
import csv, math, sys
from collections import defaultdict
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np

_HERE          = Path(__file__).resolve().parent
_EXP_DIR       = _HERE.parent
_RESULTS_DIR   = _EXP_DIR / "results"
_ANALYSIS_DIR  = _HERE
_CSV_PATH      = _RESULTS_DIR / "all_results.csv"
_SRC_DIR       = _EXP_DIR.parent / "src"

sys.path.insert(0, str(_SRC_DIR))

VARIANTS = ["original","root_enum","child_perm","child_2opt",
            "edge_swap","vertex_enum","all_variants"]

VARIANT_LABELS = {
    "original":    "Original",
    "root_enum":   "Enum. Raiz",
    "child_perm":  "Perm. Filhos",
    "child_2opt":  "2-opt Filhos",
    "edge_swap":   "Edge-swap MST",
    "vertex_enum": "Enum. Vertice",
    "all_variants":"Todos Refinamentos",
}

COLORS = {
    "original":    "#2196F3",
    "root_enum":   "#4CAF50",
    "child_perm":  "#FF9800",
    "child_2opt":  "#9C27B0",
    "edge_swap":   "#F44336",
    "vertex_enum": "#00BCD4",
    "all_variants":"#795548",
}

# ── Carga e limpeza dos dados ────────────────────────────────────────────────

def load_data():
    rows = []
    with open(_CSV_PATH,"r",newline="",encoding="utf-8") as f:
        for r in csv.DictReader(f):
            fo = None
            try:
                v = float(r["fo"])
                # exclui: NaN explicito, ou fo~0 com timeout (edge_swap abortado)
                if not math.isnan(v) and not (int(r["timeout"])==1 and v < 1e-9):
                    fo = v
            except Exception:
                pass
            rows.append({
                "variant":   r["variant"],
                "instance":  r["instance"],
                "n_polygons":int(r["n_polygons"]),
                "fo":        fo,
                "time_s":    float(r["time_s"]) if r["time_s"] else None,
                "timeout":   int(r["timeout"]),
                "root_enum_candidates":   int(r.get("root_enum_candidates",0) or 0),
                "edge_swap_improvements": int(r.get("edge_swap_improvements",0) or 0),
                "edge_swap_evals":        int(r.get("edge_swap_evals",0) or 0),
                "vertex_enum_evals":      int(r.get("vertex_enum_evals",0) or 0),
            })
    return rows


def build_pivot(rows):
    """Dicionario: instance -> variant -> row."""
    pivot = defaultdict(dict)
    for r in rows:
        pivot[r["instance"]][r["variant"]] = r
    return pivot


def complete_instances(pivot):
    """Instancias com todas as 7 variantes presentes e original valido."""
    out = []
    for inst, vmap in pivot.items():
        if len(vmap) < len(VARIANTS):
            continue
        if all(v in vmap for v in VARIANTS):
            orig = vmap["original"]
            if orig["fo"] is not None and orig["fo"] > 0:
                out.append(inst)
    return sorted(out)


# ── Metricas por variante ────────────────────────────────────────────────────

def compute_metrics(pivot, complete_insts):
    metrics = {}
    for vname in VARIANTS:
        fos = []; times = []; timeouts = 0; valid = 0
        delta_pct = []  # (fo_var - fo_orig) / fo_orig * 100
        improved_insts = []; degraded_insts = []; equal_insts = []

        for inst in complete_insts:
            orig_fo = pivot[inst]["original"]["fo"]
            vrow    = pivot[inst].get(vname,{})
            fo      = vrow.get("fo")
            to      = vrow.get("timeout", 0)
            ts      = vrow.get("time_s")

            if to: timeouts += 1
            if fo is not None and orig_fo is not None:
                valid += 1
                fos.append(fo)
                if ts is not None: times.append(ts)
                pct = (fo - orig_fo) / orig_fo * 100 if orig_fo > 0 else 0
                delta_pct.append(pct)
                if   fo < orig_fo - 1e-6:   improved_insts.append(inst)
                elif fo > orig_fo + 1e-6:   degraded_insts.append(inst)
                else:                        equal_insts.append(inst)

        metrics[vname] = {
            "label":       VARIANT_LABELS[vname],
            "n_valid":     valid,
            "n_timeout":   timeouts,
            "fo_values":   fos,
            "fo_mean":     np.mean(fos) if fos else float("nan"),
            "fo_median":   np.median(fos) if fos else float("nan"),
            "fo_std":      np.std(fos) if fos else float("nan"),
            "fo_min":      min(fos) if fos else float("nan"),
            "fo_max":      max(fos) if fos else float("nan"),
            "time_mean":   np.mean(times) if times else float("nan"),
            "time_median": np.median(times) if times else float("nan"),
            "time_std":    np.std(times) if times else float("nan"),
            "delta_pct":   delta_pct,
            "delta_mean":  np.mean(delta_pct) if delta_pct else float("nan"),
            "delta_median":np.median(delta_pct) if delta_pct else float("nan"),
            "n_improved":  len(improved_insts),
            "n_degraded":  len(degraded_insts),
            "n_equal":     len(equal_insts),
            "improved_insts":  improved_insts,
            "degraded_insts":  degraded_insts,
        }
    return metrics


# ── Graficos ─────────────────────────────────────────────────────────────────

def plot_fo_boxplot(metrics, out_path):
    fig, ax = plt.subplots(figsize=(13, 6))
    data    = [metrics[v]["fo_values"] for v in VARIANTS]
    labels  = [VARIANT_LABELS[v].replace(" ","\n") for v in VARIANTS]
    colors  = [COLORS[v] for v in VARIANTS]

    bp = ax.boxplot(data, patch_artist=True, notch=False, vert=True,
                    widths=0.55, showfliers=True,
                    flierprops=dict(marker="o", markersize=3, alpha=0.4))
    for patch, color in zip(bp["boxes"], colors):
        patch.set_facecolor(color); patch.set_alpha(0.7)
    for median in bp["medians"]:
        median.set_color("black"); median.set_linewidth(2)

    ax.set_xticklabels(labels, fontsize=9)
    ax.set_ylabel("Funcao Objetivo (FO)", fontsize=11)
    ax.set_title("Distribuicao da FO por Variante\n(instancias completas com FO valida)",
                 fontsize=12, fontweight="bold")
    ax.grid(axis="y", alpha=0.3)
    ax.set_yscale("log")
    plt.tight_layout()
    plt.savefig(str(out_path), dpi=120, bbox_inches="tight")
    plt.close()
    print(f"  Salvo: {out_path.name}")


def plot_delta_bar(metrics, out_path):
    """Barra de delta % medio em relacao ao original."""
    non_orig = [v for v in VARIANTS if v != "original"]
    deltas   = [metrics[v]["delta_mean"] for v in non_orig]
    colors   = [COLORS[v] for v in non_orig]
    labels   = [VARIANT_LABELS[v] for v in non_orig]

    fig, ax = plt.subplots(figsize=(10, 5))
    bars = ax.bar(range(len(non_orig)), deltas, color=colors, alpha=0.8, edgecolor="black")
    ax.axhline(0, color="black", linewidth=1.2, linestyle="--")
    ax.set_xticks(range(len(non_orig)))
    ax.set_xticklabels(labels, rotation=20, ha="right", fontsize=9)
    ax.set_ylabel("Delta FO medio (%) vs Original", fontsize=11)
    ax.set_title("Impacto medio de cada refinamento\n(negativo = melhora, positivo = piora)",
                 fontsize=12, fontweight="bold")
    for bar, val in zip(bars, deltas):
        ax.text(bar.get_x()+bar.get_width()/2, val + (0.02 if val >= 0 else -0.05),
                f"{val:+.3f}%", ha="center", va="bottom" if val>=0 else "top", fontsize=8)
    ax.grid(axis="y", alpha=0.3)
    plt.tight_layout()
    plt.savefig(str(out_path), dpi=120, bbox_inches="tight")
    plt.close()
    print(f"  Salvo: {out_path.name}")


def plot_improvement_count(metrics, out_path):
    """Quantas instancias cada variante melhora/degrada/iguala."""
    non_orig = [v for v in VARIANTS if v != "original"]
    n = len(non_orig)
    x = np.arange(n)
    w = 0.25

    fig, ax = plt.subplots(figsize=(11, 5))
    imp = [metrics[v]["n_improved"]  for v in non_orig]
    deg = [metrics[v]["n_degraded"]  for v in non_orig]
    equ = [metrics[v]["n_equal"]     for v in non_orig]

    ax.bar(x - w, imp, w, label="Melhorou", color="#4CAF50", alpha=0.85)
    ax.bar(x,     equ, w, label="Igual",    color="#2196F3", alpha=0.85)
    ax.bar(x + w, deg, w, label="Piorou",   color="#F44336", alpha=0.85)
    ax.set_xticks(x)
    ax.set_xticklabels([VARIANT_LABELS[v] for v in non_orig], rotation=15, ha="right", fontsize=9)
    ax.set_ylabel("N. instancias", fontsize=11)
    ax.set_title("Impacto de cada refinamento por instancia", fontsize=12, fontweight="bold")
    ax.legend(fontsize=9)
    ax.grid(axis="y", alpha=0.3)
    plt.tight_layout()
    plt.savefig(str(out_path), dpi=120, bbox_inches="tight")
    plt.close()
    print(f"  Salvo: {out_path.name}")


def plot_time_comparison(metrics, out_path):
    """Tempo medio de execucao por variante."""
    fig, ax = plt.subplots(figsize=(10, 5))
    times  = [metrics[v]["time_mean"]   for v in VARIANTS]
    errors = [metrics[v]["time_std"]    for v in VARIANTS]
    labels = [VARIANT_LABELS[v]         for v in VARIANTS]
    colors = [COLORS[v]                 for v in VARIANTS]

    bars = ax.bar(range(len(VARIANTS)), times, color=colors, alpha=0.8,
                  edgecolor="black", yerr=errors, capsize=4)
    ax.set_xticks(range(len(VARIANTS)))
    ax.set_xticklabels(labels, rotation=20, ha="right", fontsize=9)
    ax.set_ylabel("Tempo medio (s)", fontsize=11)
    ax.set_title("Tempo medio de execucao por variante (mean +/- std)",
                 fontsize=12, fontweight="bold")
    ax.grid(axis="y", alpha=0.3)
    plt.tight_layout()
    plt.savefig(str(out_path), dpi=120, bbox_inches="tight")
    plt.close()
    print(f"  Salvo: {out_path.name}")


def plot_fo_vs_size(pivot, complete_insts, out_path):
    """FO por tamanho de instancia para cada variante."""
    fig, ax = plt.subplots(figsize=(12, 6))
    for vname in VARIANTS:
        xs, ys = [], []
        for inst in complete_insts:
            row = pivot[inst].get(vname, {})
            fo  = row.get("fo")
            n   = row.get("n_polygons", pivot[inst]["original"]["n_polygons"])
            if fo is not None:
                xs.append(n); ys.append(fo)
        if xs:
            ax.scatter(xs, ys, label=VARIANT_LABELS[vname], color=COLORS[vname],
                       alpha=0.55, s=18)
    ax.set_xlabel("Numero de poligonos", fontsize=11)
    ax.set_ylabel("FO", fontsize=11)
    ax.set_title("FO x Tamanho da instancia por variante", fontsize=12, fontweight="bold")
    ax.legend(fontsize=8, ncol=2)
    ax.grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig(str(out_path), dpi=120, bbox_inches="tight")
    plt.close()
    print(f"  Salvo: {out_path.name}")


def plot_delta_vs_size(pivot, complete_insts, out_path):
    """Delta % vs original por tamanho, para cada refinamento."""
    non_orig = [v for v in VARIANTS if v != "original"]
    fig, axes = plt.subplots(2, 3, figsize=(15, 8), sharex=True)
    axes_flat = axes.flatten()

    for ax, vname in zip(axes_flat, non_orig):
        xs, ys = [], []
        for inst in complete_insts:
            orig_fo = pivot[inst]["original"]["fo"]
            row     = pivot[inst].get(vname, {})
            fo      = row.get("fo")
            n       = pivot[inst]["original"]["n_polygons"]
            if fo is not None and orig_fo and orig_fo > 0:
                xs.append(n)
                ys.append((fo - orig_fo) / orig_fo * 100)
        ax.scatter(xs, ys, color=COLORS[vname], alpha=0.6, s=20)
        ax.axhline(0, color="black", linewidth=1, linestyle="--")
        ax.set_title(VARIANT_LABELS[vname], fontsize=9, fontweight="bold")
        ax.set_ylabel("Delta FO (%)", fontsize=8)
        ax.set_xlabel("N. poligonos", fontsize=8)
        ax.grid(alpha=0.3)

    plt.suptitle("Delta FO (%) vs. tamanho da instancia por refinamento",
                 fontsize=12, fontweight="bold")
    plt.tight_layout()
    plt.savefig(str(out_path), dpi=120, bbox_inches="tight")
    plt.close()
    print(f"  Salvo: {out_path.name}")


def plot_timeout_rate(pivot, complete_insts, out_path):
    """Taxa de timeout por variante e faixa de tamanho."""
    sizes_all = [pivot[i]["original"]["n_polygons"] for i in complete_insts]
    max_s = max(sizes_all) if sizes_all else 1
    bins  = [0, 5, 10, 15, 20, max_s+1]
    bin_labels = ["1-5","6-10","11-15","16-20",f"21-{max_s}"]

    fig, ax = plt.subplots(figsize=(11, 5))
    x = np.arange(len(bin_labels))
    w = 0.13
    non_orig = [v for v in VARIANTS if v != "original"]

    for i, vname in enumerate(non_orig):
        rates = []
        for b in range(len(bin_labels)):
            lo, hi = bins[b], bins[b+1]
            insts_in_bin = [inst for inst in complete_insts
                            if lo < pivot[inst]["original"]["n_polygons"] <= hi]
            if not insts_in_bin:
                rates.append(0); continue
            to_n = sum(1 for inst in insts_in_bin
                       if pivot[inst].get(vname, {}).get("timeout",0))
            rates.append(100 * to_n / len(insts_in_bin))
        ax.bar(x + i*w, rates, w, label=VARIANT_LABELS[vname],
               color=COLORS[vname], alpha=0.8, edgecolor="black")

    ax.set_xticks(x + w*2.5)
    ax.set_xticklabels(bin_labels, fontsize=9)
    ax.set_ylabel("Taxa de timeout (%)", fontsize=11)
    ax.set_xlabel("Faixa de n. poligonos", fontsize=11)
    ax.set_title("Taxa de timeout por refinamento e tamanho de instancia",
                 fontsize=12, fontweight="bold")
    ax.legend(fontsize=7, ncol=2)
    ax.grid(axis="y", alpha=0.3)
    plt.tight_layout()
    plt.savefig(str(out_path), dpi=120, bbox_inches="tight")
    plt.close()
    print(f"  Salvo: {out_path.name}")


def plot_heatmap_improvements(pivot, complete_insts, out_path):
    """Heatmap: instancia x variante, cor = delta%."""
    non_orig = [v for v in VARIANTS if v != "original"]
    insts_sorted = sorted(complete_insts,
                          key=lambda i: pivot[i]["original"]["n_polygons"])
    n_inst  = len(insts_sorted)
    n_var   = len(non_orig)

    matrix = np.full((n_inst, n_var), float("nan"))
    for i, inst in enumerate(insts_sorted):
        orig_fo = pivot[inst]["original"]["fo"]
        for j, vname in enumerate(non_orig):
            fo = pivot[inst].get(vname, {}).get("fo")
            if fo is not None and orig_fo and orig_fo > 0:
                matrix[i, j] = (fo - orig_fo) / orig_fo * 100

    fig, ax = plt.subplots(figsize=(max(10, n_var*1.5), max(8, n_inst*0.25)))
    cmap = plt.cm.RdYlGn_r
    vmax = max(abs(np.nanmin(matrix)), abs(np.nanmax(matrix)), 0.01)
    im   = ax.imshow(matrix, aspect="auto", cmap=cmap,
                     vmin=-vmax, vmax=vmax, interpolation="nearest")

    ax.set_xticks(range(n_var))
    ax.set_xticklabels([VARIANT_LABELS[v] for v in non_orig], rotation=30,
                       ha="right", fontsize=8)
    ax.set_yticks(range(n_inst))
    short = [f"{inst[:28]} ({pivot[inst]['original']['n_polygons']}p)"
             for inst in insts_sorted]
    ax.set_yticklabels(short, fontsize=6)
    ax.set_title("Heatmap: Delta FO (%) por instancia x variante\n"
                 "(verde=melhora, vermelho=piora, branco=igual)",
                 fontsize=11, fontweight="bold")
    plt.colorbar(im, ax=ax, label="Delta FO (%)", shrink=0.8)
    plt.tight_layout()
    plt.savefig(str(out_path), dpi=100, bbox_inches="tight")
    plt.close()
    print(f"  Salvo: {out_path.name}")


# ── Excel ────────────────────────────────────────────────────────────────────

def _ensure_openpyxl():
    """Tenta importar openpyxl; se falhar, tenta instalar via pip. Retorna True se ok."""
    try:
        import openpyxl  # noqa: F401
        return True
    except ImportError:
        pass
    print("  openpyxl nao encontrado, tentando instalar...")
    import subprocess
    for flags in (["--break-system-packages", "-q"], ["-q"], ["--user", "-q"]):
        r = subprocess.run(
            [sys.executable, "-m", "pip", "install", "openpyxl"] + flags,
            capture_output=True)
        if r.returncode == 0:
            try:
                import openpyxl  # noqa: F401
                return True
            except ImportError:
                pass
    return False


def _build_excel_csv_fallback(pivot, complete_insts, metrics, out_path):
    """Gera CSVs de resumo quando openpyxl nao esta disponivel."""
    base = out_path.with_suffix("")
    # 1. Resumo de métricas
    with open(str(base) + "_resumo.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["Variante", "FO_median", "Delta_%", "N_melhora", "N_piora",
                    "N_empate", "N_timeout", "Tempo_med_s"])
        for vname in VARIANTS:
            m = metrics.get(vname, {})
            w.writerow([
                VARIANT_LABELS.get(vname, vname),
                f"{m.get('fo_med', float('nan')):.4f}",
                f"{m.get('delta_med', float('nan')):.4f}",
                m.get("n_better", 0), m.get("n_worse", 0),
                m.get("n_equal", 0),  m.get("n_timeout", 0),
                f"{m.get('time_med', float('nan')):.4f}",
            ])
    # 2. Tabela pivot por instância
    with open(str(base) + "_pivot.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["instancia", "n_poly"] + [VARIANT_LABELS.get(v,v) for v in VARIANTS])
        for iname in sorted(complete_insts):
            row_d = pivot.get(iname, {})
            n_poly = row_d.get("n_poly", "")
            fos = [row_d.get(v, {}).get("fo", "") for v in VARIANTS]
            fos_fmt = [f"{x:.4f}" if isinstance(x, float) else "" for x in fos]
            w.writerow([iname, n_poly] + fos_fmt)
    print(f"  CSVs de fallback salvos em {base}_resumo.csv e {base}_pivot.csv")


def build_excel(pivot, complete_insts, metrics, plot_paths, out_path):
    if not _ensure_openpyxl():
        print("  openpyxl nao disponivel — gerando CSVs de fallback.")
        _build_excel_csv_fallback(pivot, complete_insts, metrics, out_path)
        return

    import openpyxl
    from openpyxl.styles import (Font, PatternFill, Alignment,
                                 Border, Side)
    from openpyxl.utils import get_column_letter
    try:
        from openpyxl.drawing.image import Image as XLImage
    except Exception:
        XLImage = None

    wb = openpyxl.Workbook()

    # ── Estilos ───────────────────────────────────────────────────────────────
    HDR_FILL = PatternFill("solid", fgColor="1F4E79")
    HDR_FONT = Font(color="FFFFFF", bold=True, size=10)
    SUB_FILL = PatternFill("solid", fgColor="D6E4F0")
    SUB_FONT = Font(bold=True, size=10)
    OK_FILL  = PatternFill("solid", fgColor="C6EFCE")
    OK_FONT  = Font(color="276221", bold=True)
    BAD_FILL = PatternFill("solid", fgColor="FFC7CE")
    BAD_FONT = Font(color="9C0006")
    NEUTRAL  = PatternFill("solid", fgColor="FFEB9C")
    thin_side= Side(style="thin", color="BFBFBF")
    thin_brd = Border(left=thin_side,right=thin_side,top=thin_side,bottom=thin_side)
    center   = Alignment(horizontal="center", vertical="center", wrap_text=True)
    right_al = Alignment(horizontal="right")
    N2       = "#,##0.00"
    N4       = "#,##0.0000"
    PCT      = "0.00%"

    def header_row(ws, row_n, values, widths=None):
        for c, v in enumerate(values, 1):
            cell = ws.cell(row=row_n, column=c, value=v)
            cell.fill = HDR_FILL; cell.font = HDR_FONT
            cell.alignment = center; cell.border = thin_brd
        if widths:
            for c, w in enumerate(widths, 1):
                ws.column_dimensions[get_column_letter(c)].width = w

    def data_cell(ws, r, c, val, fmt=None, fill=None, font=None):
        cell = ws.cell(row=r, column=c, value=val)
        cell.border = thin_brd
        if fmt:   cell.number_format = fmt
        if fill:  cell.fill = fill
        if font:  cell.font = font
        cell.alignment = right_al if isinstance(val,(int,float)) else Alignment()
        return cell

    # ================================================================
    # ABA 1 – Resumo Executivo
    # ================================================================
    ws1 = wb.active
    ws1.title = "Resumo Executivo"
    ws1.sheet_view.showGridLines = False

    title = ws1.cell(row=1, column=1,
                     value="Estudo Experimental: Refinamentos da Heuristica de Corte a Laser")
    title.font = Font(bold=True, size=14, color="1F4E79")
    ws1.merge_cells("A1:K1")
    ws1.row_dimensions[1].height = 28

    ws1.cell(row=2,column=1, value=f"Instancias analisadas: {len(complete_insts)}  |  "
             f"Variantes: {len(VARIANTS)}  |  Periodo: experimentos com TL proporcional (5x original)")
    ws1.merge_cells("A2:K2")
    ws1.row_dimensions[3].height = 10

    cols = ["Variante","Classificacao","N Validos","N Timeouts",
            "FO Media","FO Mediana","FO Std","FO Min","FO Max",
            "Tempo Medio (s)","Delta FO Medio (%)","Delta Mediana (%)","Melhorou","Igual","Piorou"]
    header_row(ws1, 4, cols,
               [22,20,10,12,14,14,12,14,14,14,16,15,10,8,8])

    CLASSIF = {
        "original":    "Construtiva (base)",
        "root_enum":   "Enum. exaustiva – raiz",
        "child_perm":  "Enum. exaustiva – filhos",
        "child_2opt":  "Busca local – 2-opt filhos",
        "edge_swap":   "Busca local – edge-swap MST",
        "vertex_enum": "Enum. exaustiva – vertice ini.",
        "all_variants":"Todos combinados",
    }

    for row_i, vname in enumerate(VARIANTS, 5):
        m   = metrics[vname]
        dm  = m["delta_mean"]
        # decide cor da linha
        if vname == "original":
            rfill = PatternFill("solid", fgColor="E3F2FD")
            rfont = Font(bold=True, size=9)
        elif not math.isnan(dm) and dm < -1e-4:
            rfill = OK_FILL; rfont = Font(color="276221", size=9)
        elif not math.isnan(dm) and dm > 1e-4:
            rfill = BAD_FILL; rfont = BAD_FONT
        else:
            rfill = PatternFill("solid", fgColor="F5F5F5"); rfont = Font(size=9)

        vals = [
            VARIANT_LABELS[vname], CLASSIF[vname],
            m["n_valid"], m["n_timeout"],
            m["fo_mean"] if not math.isnan(m["fo_mean"]) else "N/A",
            m["fo_median"] if not math.isnan(m["fo_median"]) else "N/A",
            m["fo_std"] if not math.isnan(m["fo_std"]) else "N/A",
            m["fo_min"] if not math.isnan(m["fo_min"]) else "N/A",
            m["fo_max"] if not math.isnan(m["fo_max"]) else "N/A",
            m["time_mean"] if not math.isnan(m["time_mean"]) else "N/A",
            dm/100 if not math.isnan(dm) else "N/A",
            m["delta_median"]/100 if not math.isnan(m["delta_median"]) else "N/A",
            m["n_improved"], m["n_equal"], m["n_degraded"],
        ]
        fmts = [None,None,None,None,N2,N2,N2,N2,N2,N4,PCT,PCT,None,None,None]

        for c, (val, fmt) in enumerate(zip(vals, fmts), 1):
            cell = data_cell(ws1, row_i, c, val, fmt, rfill, rfont)
            if c == 1: cell.font = Font(bold=True, size=9,
                                        color=rfont.color if rfont.color else "000000")

    ws1.freeze_panes = "A5"

    # ================================================================
    # ABA 2 – Detalhes por Instancia
    # ================================================================
    ws2 = wb.create_sheet("Detalhes por Instancia")
    ws2.sheet_view.showGridLines = False

    cols2 = (["Instancia","N Poligonos","FO Original","Tempo Orig (s)"] +
             [f"FO {VARIANT_LABELS[v]}" for v in VARIANTS[1:]] +
             [f"Delta% {VARIANT_LABELS[v]}" for v in VARIANTS[1:]] +
             [f"TO {VARIANT_LABELS[v]}" for v in VARIANTS[1:]])
    header_row(ws2, 1, cols2)
    for c in range(1, len(cols2)+1):
        w = 30 if c==1 else 10
        ws2.column_dimensions[get_column_letter(c)].width = w

    for row_i, inst in enumerate(sorted(complete_insts,
                                        key=lambda i: pivot[i]["original"]["n_polygons"]), 2):
        orig = pivot[inst]["original"]
        fo_o = orig["fo"]
        ts_o = orig["time_s"]
        ws2.cell(row=row_i, column=1, value=inst).border = thin_brd
        data_cell(ws2, row_i, 2, pivot[inst]["original"]["n_polygons"])
        data_cell(ws2, row_i, 3, fo_o, N2)
        data_cell(ws2, row_i, 4, ts_o, N4)

        non_orig = VARIANTS[1:]
        for col_offset, vname in enumerate(non_orig):
            vrow = pivot[inst].get(vname, {})
            fo_v = vrow.get("fo")
            to_v = vrow.get("timeout", 0)

            # FO
            c_fo = 5 + col_offset
            if fo_v is not None:
                fill_fo = None
                if fo_o and fo_v < fo_o - 1e-6: fill_fo = OK_FILL
                elif fo_o and fo_v > fo_o + 1e-6: fill_fo = BAD_FILL
                data_cell(ws2, row_i, c_fo, fo_v, N2, fill_fo)
            else:
                c = ws2.cell(row=row_i, column=c_fo, value="TO" if to_v else "-")
                c.fill = NEUTRAL; c.border = thin_brd

        for col_offset, vname in enumerate(non_orig):
            vrow = pivot[inst].get(vname, {})
            fo_v = vrow.get("fo")
            c_dt = 5 + len(non_orig) + col_offset
            if fo_v is not None and fo_o and fo_o > 0:
                delta = (fo_v - fo_o) / fo_o
                fill_d = None
                if delta < -1e-6: fill_d = OK_FILL
                elif delta > 1e-6: fill_d = BAD_FILL
                data_cell(ws2, row_i, c_dt, delta, PCT, fill_d)
            else:
                ws2.cell(row=row_i, column=c_dt, value="-").border = thin_brd

        for col_offset, vname in enumerate(non_orig):
            to_v = pivot[inst].get(vname, {}).get("timeout", 0)
            c_to = 5 + 2*len(non_orig) + col_offset
            cell = ws2.cell(row=row_i, column=c_to,
                            value="SIM" if to_v else "NAO")
            cell.fill = (NEUTRAL if to_v else
                         PatternFill("solid", fgColor="F5F5F5"))
            cell.border = thin_brd; cell.alignment = center

    ws2.freeze_panes = "C2"

    # ================================================================
    # ABA 3 – Instancias com Melhoria
    # ================================================================
    ws3 = wb.create_sheet("Instancias Melhoradas")
    ws3.sheet_view.showGridLines = False

    cols3 = ["Variante","Instancia","N Poligonos",
             "FO Original","FO Variante","Delta Absoluto","Delta (%)","Tempo Orig (s)","Tempo Var (s)"]
    header_row(ws3, 1, cols3, [20,40,12,14,14,14,12,13,12])

    row_i = 2
    for vname in VARIANTS[1:]:
        for inst in metrics[vname]["improved_insts"]:
            orig = pivot[inst]["original"]
            vrow = pivot[inst].get(vname, {})
            fo_o = orig["fo"]
            fo_v = vrow.get("fo")
            if fo_v is None or fo_o is None: continue
            delta_abs = fo_v - fo_o
            delta_pct = (fo_v - fo_o) / fo_o
            vals = [VARIANT_LABELS[vname], inst,
                    orig["n_polygons"],
                    fo_o, fo_v, delta_abs, delta_pct,
                    orig["time_s"], vrow.get("time_s")]
            fmts = [None,None,None,N2,N2,N2,PCT,N4,N4]
            for c, (v,f) in enumerate(zip(vals,fmts),1):
                cell = data_cell(ws3, row_i, c, v, f, OK_FILL if c>=4 else None)
            row_i += 1

    if row_i == 2:
        ws3.cell(row=2, column=1, value="Nenhuma instancia com melhoria encontrada.")

    ws3.freeze_panes = "A2"

    # ================================================================
    # ABA 4 – Metricas por Variante (detalhado)
    # ================================================================
    ws4 = wb.create_sheet("Metricas Variantes")
    ws4.sheet_view.showGridLines = False

    r = 1
    for vname in VARIANTS:
        m = metrics[vname]
        ws4.cell(row=r, column=1, value=VARIANT_LABELS[vname]).font = SUB_FONT
        ws4.cell(row=r, column=1).fill = SUB_FILL
        ws4.merge_cells(f"A{r}:D{r}")
        r += 1

        pairs = [
            ("Classificacao",     CLASSIF[vname]),
            ("N. validos",        m["n_valid"]),
            ("N. timeouts",       m["n_timeout"]),
            ("FO Media",          round(m["fo_mean"],4)   if not math.isnan(m["fo_mean"])   else "N/A"),
            ("FO Mediana",        round(m["fo_median"],4) if not math.isnan(m["fo_median"]) else "N/A"),
            ("FO Std",            round(m["fo_std"],4)    if not math.isnan(m["fo_std"])    else "N/A"),
            ("FO Minima",         round(m["fo_min"],4)    if not math.isnan(m["fo_min"])    else "N/A"),
            ("FO Maxima",         round(m["fo_max"],4)    if not math.isnan(m["fo_max"])    else "N/A"),
            ("Tempo Medio (s)",   round(m["time_mean"],4) if not math.isnan(m["time_mean"]) else "N/A"),
            ("Delta% Medio",      f"{m['delta_mean']:+.4f}%" if not math.isnan(m["delta_mean"]) else "N/A"),
            ("Delta% Mediana",    f"{m['delta_median']:+.4f}%" if not math.isnan(m["delta_median"]) else "N/A"),
            ("N. melhorou",       m["n_improved"]),
            ("N. piorou",         m["n_degraded"]),
            ("N. igual",          m["n_equal"]),
        ]
        for label, val in pairs:
            ws4.cell(row=r, column=1, value=label).font = Font(size=9)
            ws4.cell(row=r, column=2, value=val).font   = Font(size=9)
            ws4.cell(row=r, column=2).alignment = right_al
            r += 1
        r += 1

    ws4.column_dimensions["A"].width = 22
    ws4.column_dimensions["B"].width = 20

    # ================================================================
    # ABA 5 – Graficos
    # ================================================================
    ws5 = wb.create_sheet("Graficos")
    ws5.sheet_view.showGridLines = False
    ws5.cell(row=1,column=1,
             value="Graficos gerados automaticamente").font = Font(bold=True, size=12)

    row_img = 3
    for pname, ppath in plot_paths.items():
        if ppath.exists() and XLImage is not None:
            try:
                img = XLImage(str(ppath))
                img.width  = 640
                img.height = 360
                ws5.add_image(img, f"A{row_img}")
                ws5.cell(row=row_img, column=10, value=pname).font = Font(bold=True)
                row_img += 22
            except Exception as e:
                ws5.cell(row=row_img, column=1, value=f"[Erro ao inserir {pname}: {e}]")
                row_img += 2

    wb.save(str(out_path))
    print(f"  Excel salvo: {out_path.name}")


# ── Main ─────────────────────────────────────────────────────────────────────

def main():
    print("="*60)
    print("  ANALISE COMPARATIVA – Heuristica de Corte a Laser")
    print("="*60)

    # Carrega dados
    print("\n[1] Carregando dados...")
    rows = load_data()
    pivot = build_pivot(rows)
    complete_insts = complete_instances(pivot)
    print(f"    {len(rows)} linhas | {len(complete_insts)} instancias completas")

    # Metricas
    print("[2] Calculando metricas...")
    metrics = compute_metrics(pivot, complete_insts)
    for vname in VARIANTS:
        m = metrics[vname]
        dm = m["delta_mean"]
        print(f"    {VARIANT_LABELS[vname]:<22} | FO_med={m['fo_median']:>9.3f} "
              f"| Delta={dm:>+8.4f}% | Melhora={m['n_improved']:>3} "
              f"| TO={m['n_timeout']:>3}")

    # Graficos
    print("[3] Gerando graficos...")
    gdir = _ANALYSIS_DIR / "plots"
    gdir.mkdir(exist_ok=True)
    plot_paths = {
        "FO Boxplot":           gdir/"01_fo_boxplot.png",
        "Delta Medio (barra)":  gdir/"02_delta_bar.png",
        "Contagem Melhora/Piora":gdir/"03_improvement_count.png",
        "Tempo Execucao":       gdir/"04_time_comparison.png",
        "FO vs Tamanho":        gdir/"05_fo_vs_size.png",
        "Delta vs Tamanho":     gdir/"06_delta_vs_size.png",
        "Timeout por Tamanho":  gdir/"07_timeout_rate.png",
        "Heatmap Delta":        gdir/"08_heatmap.png",
    }
    plot_fo_boxplot(metrics, plot_paths["FO Boxplot"])
    plot_delta_bar(metrics, plot_paths["Delta Medio (barra)"])
    plot_improvement_count(metrics, plot_paths["Contagem Melhora/Piora"])
    plot_time_comparison(metrics, plot_paths["Tempo Execucao"])
    plot_fo_vs_size(pivot, complete_insts, plot_paths["FO vs Tamanho"])
    plot_delta_vs_size(pivot, complete_insts, plot_paths["Delta vs Tamanho"])
    plot_timeout_rate(pivot, complete_insts, plot_paths["Timeout por Tamanho"])
    plot_heatmap_improvements(pivot, complete_insts, plot_paths["Heatmap Delta"])

    # Excel
    print("[4] Gerando relatorio Excel...")
    xl_path = _EXP_DIR.parent / "relatorio_experimentos.xlsx"
    build_excel(pivot, complete_insts, metrics, plot_paths, xl_path)

    print(f"\n{'='*60}")
    print(f"  CONCLUIDO! Relatorio: {xl_path.name}")
    print(f"{'='*60}")


if __name__=="__main__":
    main()
