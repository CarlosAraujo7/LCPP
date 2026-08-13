# -*- coding: utf-8 -*-
"""
Converte RELATORIO_EVOLUCAO_LCPP.md em:
  - RELATORIO_EVOLUCAO_LCPP.html  (standalone, imagens embutidas em base64, unicode preservado)
  - RELATORIO_EVOLUCAO_LCPP.pdf   (xhtml2pdf, fonte Calibri, simbolos matematicos raros
                                   substituidos por texto legivel para garantir renderizacao)
"""
import os
import base64
import re
import markdown
from xhtml2pdf import pisa

PAPER = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MD    = os.path.join(PAPER, "RELATORIO_EVOLUCAO_LCPP.md")
FIGDIR= os.path.join(PAPER, "relatorio_figs")
HTML_OUT = os.path.join(PAPER, "RELATORIO_EVOLUCAO_LCPP.html")
PDF_OUT  = os.path.join(PAPER, "RELATORIO_EVOLUCAO_LCPP.pdf")

CSS = """
body { font-family: Calibri, Arial, sans-serif; font-size: 11pt; color: #1a1a1a;
       line-height: 1.5; max-width: 900px; margin: 0 auto; padding: 24px; }
h1 { font-size: 21pt; color: #0b3d62; border-bottom: 3px solid #0b3d62; padding-bottom: 8px; }
h2 { font-size: 15pt; color: #0b3d62; border-bottom: 1px solid #79a0c8; padding-bottom: 3px;
     margin-top: 24px; }
h3 { font-size: 12.5pt; color: #14507a; }
h4 { font-size: 11.5pt; color: #14507a; }
table { border-collapse: collapse; width: 100%; margin: 12px 0; }
th, td { border: 1px solid #b9c6d3; padding: 5px 8px; vertical-align: top; }
th { background: #0b3d62; color: #fff; }
tr:nth-child(even) td { background: #eef3f8; }
blockquote { border-left: 4px solid #79a0c8; margin: 10px 0; padding-left: 12px; color: #444; }
code { background: #eef0f2; padding: 1px 4px; font-family: Consolas, monospace; font-size: 9.5pt; }
pre { background: #f4f6f8; padding: 10px; border: 1px solid #d4dbe3; overflow-x: auto; }
img { max-width: 100%; height: auto; border: 1px solid #ccd6e0; margin: 8px 0; }
a { color: #0b3d62; }
hr { border: none; border-top: 1px solid #ccd6e0; margin: 18px 0; }
strong { color: #0b3d62; }
"""

# ---------------------------------------------------------------- helpers
def embed_images_base64(html, figdir):
    """Troca <img src='relatorio_figs/xxx.png'> por data URI base64 (HTML standalone)."""
    def _rep(m):
        rel = m.group(1)
        path = os.path.join(figdir, os.path.basename(rel))
        if os.path.exists(path):
            b64 = base64.b64encode(open(path, "rb").read()).decode("ascii")
            return f'<img src="data:image/png;base64,{b64}" alt="{os.path.basename(rel)}" />'
        return m.group(0)
    return re.sub(r'src="([^"]+\.png)"', _rep, html)


def sanitize_pdf(text):
    """Substitui simbolos matematicos raros por texto legivel (para o PDF com Calibri)."""
    subs = [
        ("\u2229", " (intersec\u00e7\u00e3o) "),   # ∩
        ("\u2208", " \u2208 "),                      # ∈ (Calibri tem; mantem)
        ("\u227a", " (antes de) "),                  # ≺
        ("\u2205", " (vazio) "),                     # ∅
        ("\u2192", " \u2192 "),                      # → mantem (Calibri tem seta? troca p/ seguranca)
        ("\u2248", " ~ "),                           # ≈
        ("\u00b7", " \u00b7 "),                      # · mantem
    ]
    for a, b in subs:
        text = text.replace(a, b)
    return text

# ---------------------------------------------------------------- build HTML
md_text = open(MD, encoding="utf-8").read()
body_html = markdown.markdown(md_text, extensions=["tables", "fenced_code", "sane_lists"])
full = f"""<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8">
<title>Relatório de Evolução do LCPP — EJOR</title>
<style>{CSS}</style></head>
<body>{body_html}</body></html>"""
full = embed_images_base64(full, FIGDIR)
open(HTML_OUT, "w", encoding="utf-8").write(full)
print("HTML gerado:", HTML_OUT)

# ---------------------------------------------------------------- build PDF
pdf_md = sanitize_pdf(md_text)
pdf_body = markdown.markdown(pdf_md, extensions=["tables", "fenced_code", "sane_lists"])
pdf_css = CSS.replace("max-width: 900px;", "").replace("body {", "body {")
# fonte Calibri para o PDF + cor de fundo de linhas pares simples (xhtml2pdf nao tem nth-child)
pdf_css = pdf_css.replace("tr:nth-child(even) td { background: #eef3f8; }", "")
pdf_html = f"""<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8">
<title>Relatório de Evolução do LCPP — EJOR</title>
<style>
@font-face {{ font-family: 'Calibri'; src: url('file:///C:/Windows/Fonts/calibri.ttf'); }}
{pdf_css}
</style></head><body>{pdf_body}</body></html>"""

with open(PDF_OUT, "w+b") as f:
    status = pisa.CreatePDF(
        pdf_html, dest=f,
        base_url="file:///" + PAPER.replace("\\", "/") + "/",
        encoding="utf-8",
    )
print("PDF gerado:", PDF_OUT, "| erros:", status.err)
