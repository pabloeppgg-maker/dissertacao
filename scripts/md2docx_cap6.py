# -*- coding: utf-8 -*-
"""Gera o .docx de conferência do Capítulo 6.

Difere do `md2docx.py` (Caps. 1–5) em dois pontos: o Cap. 6 tem **imagens**
(gráficos) e **tabelas de dados**, que precisam ser embutidas no documento.
Mantém a mesma formatação: Times New Roman 12, entrelinha 1,5, justificado,
recuo de 1,25 cm na primeira linha; citação longa com recuo de 4 cm, fonte 10,
espaço simples; título de figura/tabela centralizado em negrito e fonte em 10.

Uso:  python scripts/md2docx_cap6.py [AAAA-MM-DD]
"""
import re, os, sys, datetime, urllib.parse
from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CAP = os.path.join(BASE, "capitulos", "06-resultados.md")
DATA = sys.argv[1] if len(sys.argv) > 1 else datetime.date.today().isoformat()
LARGURA_IMG = Cm(15.5)          # área útil com margens ABNT (esq. 3 cm, dir. 2 cm)

doc = Document()
normal = doc.styles["Normal"]
normal.font.name = "Times New Roman"
normal.font.size = Pt(12)
rpr = normal.element.get_or_add_rPr()
rf = rpr.find(qn("w:rFonts"))
if rf is None:
    rf = OxmlElement("w:rFonts"); rpr.append(rf)
rf.set(qn("w:ascii"), "Times New Roman"); rf.set(qn("w:hAnsi"), "Times New Roman")


def add_runs(par, text):
    for i, part in enumerate(re.split(r"\*\*(.+?)\*\*", text)):
        if part == "":
            continue
        run = par.add_run(part)
        if i % 2 == 1:
            run.bold = True


def body(text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    pf = p.paragraph_format
    pf.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
    pf.space_after = Pt(0)
    pf.first_line_indent = Cm(1.25)
    add_runs(p, text)


def longquote(text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    pf = p.paragraph_format
    pf.left_indent = Cm(4)
    pf.line_spacing_rule = WD_LINE_SPACING.SINGLE
    pf.space_before = Pt(6); pf.space_after = Pt(6)
    p.add_run(text).font.size = Pt(10)


def heading(text):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
    pf.space_before = Pt(12); pf.space_after = Pt(6)
    r = p.add_run(text); r.bold = True; r.font.size = Pt(12)
    r.font.name = "Times New Roman"


def caption(text, centro=False, tamanho=10):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER if centro else WD_ALIGN_PARAGRAPH.LEFT
    pf = p.paragraph_format
    pf.line_spacing_rule = WD_LINE_SPACING.SINGLE
    pf.space_before = Pt(6) if centro else Pt(0)
    pf.space_after = Pt(3) if centro else Pt(6)
    add_runs(p, text)
    for r in p.runs:
        r.font.size = Pt(tamanho)


def imagem(caminho_md):
    rel = urllib.parse.unquote(caminho_md)
    caminho = os.path.normpath(os.path.join(BASE, "capitulos", rel))
    if not os.path.exists(caminho):
        caption(f"[FIGURA NÃO ENCONTRADA: {rel}]", centro=True)
        print("  AVISO: imagem ausente ->", caminho)
        return
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(3); p.paragraph_format.space_after = Pt(3)
    p.add_run().add_picture(caminho, width=LARGURA_IMG)
    print("  imagem embutida ->", os.path.basename(caminho))


def make_table(rows):
    ncol = max(len(r) for r in rows)
    t = doc.add_table(rows=len(rows), cols=ncol)
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for ri, row in enumerate(rows):
        for ci in range(ncol):
            p = t.cell(ri, ci).paragraphs[0]
            p.text = ""
            pf = p.paragraph_format
            pf.line_spacing_rule = WD_LINE_SPACING.SINGLE
            pf.space_after = Pt(0)
            add_runs(p, row[ci] if ci < len(row) else "")
            for run in p.runs:
                run.font.size = Pt(10)
                if ri == 0:
                    run.bold = True
            if ri == 0 or ci > 0:
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER


def flush_table(buf):
    rows = []
    for ln in buf:
        if re.match(r"^\s*\|?\s*[-:]+\s*(\|\s*[-:]+\s*)+\|?\s*$", ln):
            continue
        rows.append([c.strip() for c in ln.strip().strip("|").split("|")])
    if rows:
        make_table(rows)


h = doc.add_paragraph(); h.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = h.add_run("Capítulo 6 — Resultados: as três mediações"); r.bold = True; r.font.size = Pt(13)
s = doc.add_paragraph(); s.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = s.add_run("Versão para conferência — %s" % DATA); r.italic = True; r.font.size = Pt(11)
doc.add_paragraph()

with open(CAP, encoding="utf-8") as f:
    linhas = f.read().split("\n")

tbuf = []
for ln in linhas:
    raw = ln.rstrip("\n")
    s_ = raw.strip()
    if s_.startswith("|") and s_.endswith("|"):
        tbuf.append(raw); continue
    if tbuf:
        flush_table(tbuf); tbuf = []
    if s_ == "" or s_.startswith("<!--"):
        continue
    m = re.match(r"^!\[[^\]]*\]\(([^)]+)\)$", s_)
    if m:
        imagem(m.group(1)); continue
    if s_.startswith("### "):
        heading(s_[4:])
    elif s_.startswith("## "):
        heading(s_[3:])
    elif s_.startswith("# "):
        heading(s_[2:])
    elif s_.startswith(">"):
        longquote(s_.lstrip(">").strip())
    elif re.match(r"^\*\*(Quadro|Tabela|Gráfico|Figura)\b", s_):
        caption(s_, centro=True, tamanho=11)
    elif s_.startswith("Fonte:") or s_.startswith("Legenda:"):
        caption(s_)
    else:
        body(s_)
if tbuf:
    flush_table(tbuf)

out = os.path.join(BASE, "Cap6_conferencia_%s.docx" % DATA)
doc.save(out)
print("SALVO:", out)
