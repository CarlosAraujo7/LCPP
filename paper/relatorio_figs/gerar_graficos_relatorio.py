# -*- coding: utf-8 -*-
"""
Gera os graficos do relatorio de evolucao do LCPP a partir dos dados reais do projeto.
Saidas: paper/relatorio_figs/*.png
"""
import os
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT  = os.path.dirname(os.path.abspath(__file__))
os.makedirs(OUT, exist_ok=True)

plt.rcParams.update({
    "figure.dpi": 110, "axes.titlesize": 12, "axes.labelsize": 10,
    "xtick.labelsize": 8, "ytick.labelsize": 9, "legend.fontsize": 9,
    "font.family": "DejaVu Sans",
})

# ---------------------------------------------------------------------------
# FIG 1 - Frente 1: delta % vs PCGLNS por categoria (282 instancias proprias)
# ---------------------------------------------------------------------------
f1 = os.path.join(ROOT, "pcgtsp_comparison", "comparacao_282_FORTALECIDA.csv")
df1 = pd.read_csv(f1)

cat_map = {
    "regular": "regular (50)",
    "irregular": "irregular (50)",
    "hole": "com furo / precedencia (50)",
    "esicup_nomeada": "inspiradas na literatura (132)",
}
df1["cat_lbl"] = df1["categoria"].map(cat_map)
order = ["regular (50)", "irregular (50)", "com furo / precedencia (50)", "inspiradas na literatura (132)"]
df1 = df1[df1["cat_lbl"].notna()]

fig, ax = plt.subplots(figsize=(8.2, 4.6))
data = [df1.loc[df1["cat_lbl"] == c, "delta_pct_novo"].values for c in order]
bp = ax.boxplot(data, labels=order, showfliers=True, patch_artist=True,
                medianprops=dict(color="black", linewidth=1.4))
for patch in bp["boxes"]:
    patch.set_alpha(0.5)
ax.axhline(0, color="gray", lw=0.8, ls="--")
ax.set_ylabel("Delta % (heurística vs PCGLNS) — negativo = heurística vence")
ax.set_title("Frente 1 — Heurística vs PCGLNS nas 282 instâncias próprias (por categoria)")
ax.grid(axis="y", alpha=0.3)
tot = df1["delta_pct_novo"]
ax.text(0.01, 0.02,
        f"Total: n=282 | vitórias 282/282 (100%) | média {tot.mean():.2f}% "
        f"| mín {tot.min():.2f}% | máx {tot.max():.2f}%",
        transform=ax.transAxes, fontsize=9,
        bbox=dict(boxstyle="round,pad=0.3", fc="white", ec="gray", alpha=0.9))
plt.tight_layout()
plt.savefig(os.path.join(OUT, "fig1_frente1_delta_por_categoria.png"), bbox_inches="tight")
plt.close()

# ---------------------------------------------------------------------------
# FIG 2 - Frente 2: delta % vs PCGLNS por instancia (33 PCGTSPLIB, v19, 10 seeds)
# ---------------------------------------------------------------------------
f2 = os.path.join(ROOT, "pcgtsp_comparison", "frente2_estratificada_v19_10seeds.csv")
df2 = pd.read_csv(f2)
df2 = df2.sort_values("delta_v19_medio_pct")

fig, ax = plt.subplots(figsize=(9.5, 5.2))
col_map = {
    "1) pequenas (<=20)": "#2e8b57",
    "2) medias (21-50)": "#d9822b",
    "3) grandes (51-79)": "#3a6ea5",
    "4) muito grandes (>80)": "#a53a6e",
}
colors = df2["tier"].map(lambda t: col_map.get(t, "#888"))
x = np.arange(len(df2))
ax.bar(x, df2["delta_v19_medio_pct"], color=colors)
ax.axhline(0, color="black", lw=0.9)
ax.set_xticks(x)
ax.set_xticklabels(df2["instance"], rotation=90, fontsize=7)
ax.set_ylabel("Gap médio % vs PCGLNS (10 seeds) — negativo = heurística vence")
ax.set_title("Frente 2 — Heurística (v19) direta nas 33 instâncias reais do PCGTSPLIB")
ax.grid(axis="y", alpha=0.3)
from matplotlib.patches import Patch
handles = [Patch(facecolor=v, label=k) for k, v in col_map.items() if k in df2["tier"].values]
ax.legend(handles=handles, loc="lower left", fontsize=8, framealpha=0.9)
ax.text(0.99, 0.97,
        f"n=33 | média +{df2['delta_v19_medio_pct'].mean():.2f}% | "
        f"mediana +{df2['delta_v19_medio_pct'].median():.2f}% | "
        f"vitórias/empates: {(df2['delta_v19_medio_pct'] < 0).sum()}/33",
        transform=ax.transAxes, ha="right", va="top", fontsize=9,
        bbox=dict(boxstyle="round,pad=0.3", fc="white", ec="gray", alpha=0.9))
plt.tight_layout()
plt.savefig(os.path.join(OUT, "fig2_frente2_gap_por_instancia.png"), bbox_inches="tight")
plt.close()

# ---------------------------------------------------------------------------
# FIG 3 - Frente 2: progressao do gap medio/mediano ao longo das 12 versoes
# ---------------------------------------------------------------------------
prog = pd.DataFrame({
    "v":      ["v5\n(06/08, pós-correção)", "v6", "v8", "v10", "v11", "v12", "v19\n(atual)"],
    "media":  [12.54, 7.90, 6.59, 4.95, 4.03, 3.34, 3.04],
    "mediana":[4.65, 3.45, 3.61, 1.51, 1.86, 0.52, 0.69],
    "wins":   [0, 1, 3, 6, 5, 8, 9],
})
fig, ax = plt.subplots(figsize=(8.2, 4.6))
x = np.arange(len(prog))
ax.plot(x, prog["media"], marker="o", label="gap médio %", color="#c0392b")
ax.plot(x, prog["mediana"], marker="s", label="gap mediano %", color="#2471a3")
for i, w in enumerate(prog["wins"]):
    ax.annotate(f"wins {w}/33", (i, prog["media"][i]),
                textcoords="offset points", xytext=(0, -14), ha="center", fontsize=7.5)
ax.set_xticks(x)
ax.set_xticklabels(prog["v"], fontsize=8)
ax.set_ylabel("Gap % vs PCGLNS (33 instâncias PCGTSPLIB)")
ax.set_title("Frente 2 — Evolução do gap vs PCGLNS ao longo das versões de busca local")
ax.grid(alpha=0.3)
ax.legend(loc="upper right")
plt.tight_layout()
plt.savefig(os.path.join(OUT, "fig3_frente2_progressao_versoes.png"), bbox_inches="tight")
plt.close()

# ---------------------------------------------------------------------------
# FIG 4 - Ablação: delta % relativo à 'original' por instância (exclui timeouts)
# ---------------------------------------------------------------------------
abl = os.path.join(ROOT, "ablation_study", "results", "all_results.csv")
if os.path.exists(abl):
    df4 = pd.read_csv(abl)
    valid = df4[df4["timeout"] == 0].copy()
    orig = valid[valid["variant"] == "original"][["instance", "fo"]].rename(columns={"fo": "fo_orig"})
    merged = valid.merge(orig, on="instance", how="inner")
    merged = merged[merged["fo_orig"] > 0]
    merged["delta_pct"] = (merged["fo"] - merged["fo_orig"]) / merged["fo_orig"] * 100.0
    stats = (
        merged.groupby("variant")["delta_pct"]
        .agg(["mean", "median", "count"])
        .sort_values("median")
    )
    fig, ax = plt.subplots(figsize=(8.4, 4.4))
    x = np.arange(len(stats))
    ax.bar(x - 0.15, stats["mean"], width=0.3, label="média do delta %", color="#c0392b")
    ax.bar(x + 0.15, stats["median"], width=0.3, label="mediana do delta %", color="#2471a3")
    for i, (_, r) in enumerate(stats.iterrows()):
        ax.text(i - 0.15, r["mean"], f"{r['mean']:+.2f}", ha="center", va="bottom", fontsize=6.5)
        ax.text(i + 0.15, r["median"], f"{r['median']:+.2f}", ha="center", va="bottom", fontsize=6.5)
    ax.set_xticks(x)
    ax.set_xticklabels([f"{v}\n(n={int(c)})" for v, c in zip(stats.index, stats["count"])], fontsize=8)
    ax.axhline(0, color="black", lw=0.9)
    ax.set_ylabel("Delta % vs construção original (por instância)")
    ax.set_title("Estudo de ablação (332 instâncias) — ganho dos refinamentos pós-construtivos")
    ax.grid(axis="y", alpha=0.3)
    ax.legend(loc="best")
    plt.tight_layout()
    plt.savefig(os.path.join(OUT, "fig4_ablacao_delta_relativo.png"), bbox_inches="tight")
    plt.close()
    print("Ablação (delta % relativo à original):")
    print(stats.to_string())
else:
    print("Ablação: arquivo não encontrado")

print("Gráficos gerados em:", OUT)
