"""
gerar_apendices.py
====================
Gera os arquivos .tex dos apendices com resultados completos por instancia
(heuristica, PCGLNS, VNS) para os 4 conjuntos, a partir dos CSVs
consolidados por agregar_tudo.py. Tabelas em `longtable` (paginam
automaticamente), numeros no padrao PT-BR (virgula decimal, modo
matematico) ja usado no resto do artigo.
"""
from pathlib import Path
import pandas as pd

PASTA = str(Path(__file__).resolve().parent.parent / "pcgtsp_comparison") + "/"
SAIDA = str(Path(__file__).resolve().parent.parent / "paper/latex/sections") + "/"


def num(x, casas=2):
    if pd.isna(x):
        return "--"
    s = f"{x:.{casas}f}".replace(".", "{,}")
    return f"${s}$"


def pct(x, casas=2):
    if pd.isna(x):
        return "--"
    sinal = "+" if x >= 0 else ""
    s = f"{sinal}{x:.{casas}f}".replace(".", "{,}")
    return f"${s}\\%$"


def escapa(s):
    return str(s).replace("_", "\\_")


# ---------------------------------------------------------------------------
# Apendice A: 282 sinteticas
# ---------------------------------------------------------------------------
m282 = pd.read_csv(PASTA + "completo_por_instancia_282.csv").sort_values(["categoria", "instance"])
CAT_NOME = {"regular": "Regular", "irregular": "Irregular", "hole": "Com furo",
            "esicup_nomeada": "Inspirada em literatura"}

linhas = []
linhas.append(r"\begin{longtable}{@{}p{4.6cm}lrrrrr@{}}")
linhas.append(r"\caption{Resultado completo, por instância, das 282 instâncias sintéticas "
              r"(heurística proposta, PCGLNS e VNS fiel a \citet{zhang2024heuristic}). "
              r"$\Delta$ negativo = heurística proposta vence.}"
              r"\label{tab:apendice-282}\\")
linhas.append(r"\toprule")
linhas.append(r"Instância & Categoria & Peças & FO heur. & FO PCGLNS & $\Delta$ PCGLNS & $\Delta$ VNS \\")
linhas.append(r"\midrule")
linhas.append(r"\endfirsthead")
linhas.append(r"\multicolumn{7}{l}{\emph{(continuação da Tabela~\ref{tab:apendice-282})}} \\")
linhas.append(r"\toprule")
linhas.append(r"Instância & Categoria & Peças & FO heur. & FO PCGLNS & $\Delta$ PCGLNS & $\Delta$ VNS \\")
linhas.append(r"\midrule")
linhas.append(r"\endhead")
linhas.append(r"\bottomrule")
linhas.append(r"\endfoot")
for _, r in m282.iterrows():
    linhas.append(
        f"\\texttt{{{escapa(r['instance'])}}} & {CAT_NOME.get(r['categoria'], r['categoria'])} & "
        f"{int(r['n_polygons'])} & {num(r['fo_forte'])} & {num(r['fo_pcglns'])} & "
        f"{pct(r['delta_pcglns_pct'])} & {pct(r['delta_vns_pct'])} \\\\"
    )
linhas.append(r"\end{longtable}")
with open(SAIDA + "apendice_282.tex", "w", encoding="utf-8") as f:
    f.write("\n".join(linhas))
print(f"apendice_282.tex: {len(m282)} linhas")

# ---------------------------------------------------------------------------
# Apendice B: 50 ESICUP
# ---------------------------------------------------------------------------
m50 = pd.read_csv(PASTA + "completo_por_instancia_50.csv").sort_values(["instance", "representacao"])
REP_NOME = {"packing": "Compacta", "separated": "Separada"}

linhas = []
linhas.append(r"\begin{longtable}{@{}p{5.2cm}lrrrrr@{}}")
linhas.append(r"\caption{Resultado completo, por instância, das 50 instâncias de literatura "
              r"(ESICUP/Amaro2023): heurística proposta, PCGLNS e VNS fiel a "
              r"\citet{zhang2024heuristic}.}"
              r"\label{tab:apendice-50}\\")
linhas.append(r"\toprule")
linhas.append(r"Instância & Repr. & Peças & FO heur. & FO PCGLNS & $\Delta$ PCGLNS & $\Delta$ VNS \\")
linhas.append(r"\midrule")
linhas.append(r"\endfirsthead")
linhas.append(r"\multicolumn{7}{l}{\emph{(continuação da Tabela~\ref{tab:apendice-50})}} \\")
linhas.append(r"\toprule")
linhas.append(r"Instância & Repr. & Peças & FO heur. & FO PCGLNS & $\Delta$ PCGLNS & $\Delta$ VNS \\")
linhas.append(r"\midrule")
linhas.append(r"\endhead")
linhas.append(r"\bottomrule")
linhas.append(r"\endfoot")
for _, r in m50.iterrows():
    linhas.append(
        f"\\texttt{{{escapa(r['instance'])}}} & {REP_NOME.get(r['representacao'], r['representacao'])} & "
        f"{int(r['n_polygons'])} & {num(r['fo_forte'])} & {num(r['fo_pcglns'])} & "
        f"{pct(r['delta_pcglns_pct'])} & {pct(r['delta_vns_pct'])} \\\\"
    )
linhas.append(r"\end{longtable}")
with open(SAIDA + "apendice_50.tex", "w", encoding="utf-8") as f:
    f.write("\n".join(linhas))
print(f"apendice_50.tex: {len(m50)} linhas")

# ---------------------------------------------------------------------------
# Apendice C: 33 PCGTSPLIB
# ---------------------------------------------------------------------------
m33 = pd.read_csv(PASTA + "completo_por_instancia_33.csv").sort_values("instance")

linhas = []
linhas.append(r"\begin{longtable}{@{}lrrrrrr@{}}")
linhas.append(r"\caption{Resultado completo, por instância, das 33 instâncias reais do PCGTSPLIB "
              r"(médias de 10 sementes): heurística proposta, PCGLNS e VNS fiel a "
              r"\citet{zhang2024heuristic}.}"
              r"\label{tab:apendice-33}\\")
linhas.append(r"\toprule")
linhas.append(r"Instância & Grupos & FO heur. & FO PCGLNS & FO VNS & $\Delta$ PCGLNS & $\Delta$ VNS \\")
linhas.append(r"\midrule")
linhas.append(r"\endfirsthead")
linhas.append(r"\multicolumn{7}{l}{\emph{(continuação da Tabela~\ref{tab:apendice-33})}} \\")
linhas.append(r"\toprule")
linhas.append(r"Instância & Grupos & FO heur. & FO PCGLNS & FO VNS & $\Delta$ PCGLNS & $\Delta$ VNS \\")
linhas.append(r"\midrule")
linhas.append(r"\endhead")
linhas.append(r"\bottomrule")
linhas.append(r"\endfoot")
for _, r in m33.iterrows():
    linhas.append(
        f"\\texttt{{{escapa(r['instance'])}}} & {int(r['n_grupos'])} & {num(r['fo_heur_media'])} & "
        f"{num(r['fo_pcglns'])} & {num(r['fo_vns_media'])} & "
        f"{pct(r['delta_pcglns_pct'])} & {pct(r['delta_vns_pct'])} \\\\"
    )
linhas.append(r"\end{longtable}")
with open(SAIDA + "apendice_33.tex", "w", encoding="utf-8") as f:
    f.write("\n".join(linhas))
print(f"apendice_33.tex: {len(m33)} linhas")
