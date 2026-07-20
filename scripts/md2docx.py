# -*- coding: utf-8 -*-
"""Gera o .docx de conferência a partir dos .md de capitulos/.

Substitui o pandoc (não disponível nesta máquina). Reproduz a formatação
esperada: Times New Roman 12, entrelinha 1,5, justificado, recuo de 1,25 cm
na primeira linha; citação longa com recuo de 4 cm, fonte 10 e espaço simples;
quadros como tabela.

Uso:  python scripts/md2docx.py [AAAA-MM-DD]
      (sem argumento, usa a data de hoje no nome do arquivo de saída)
"""
import re, os, sys, datetime
from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DATA = sys.argv[1] if len(sys.argv) > 1 else datetime.date.today().isoformat()

FILES = [
    ("capitulos/01-introducao.md", True),
    ("capitulos/02-politicas-publicas-natureza-do-estado.md", True),
    ("capitulos/03-sustentabilidade-social.md", True),
    ("capitulos/04-bolsa-familia-educacao-integral.md", True),
    ("capitulos/05-percurso-metodologico.md", True),
    ("REFERENCIAS.md", False),
]

doc = Document()

normal = doc.styles["Normal"]
normal.font.name = "Times New Roman"
normal.font.size = Pt(12)
rpr = normal.element.get_or_add_rPr()
rf = rpr.find(qn('w:rFonts'))
if rf is None:
    rf = OxmlElement('w:rFonts'); rpr.append(rf)
rf.set(qn('w:ascii'), "Times New Roman"); rf.set(qn('w:hAnsi'), "Times New Roman")


def add_runs(par, text):
    for i, part in enumerate(re.split(r"\*\*(.+?)\*\*", text)):
        if part == "":
            continue
        run = par.add_run(part)
        if i % 2 == 1:
            run.bold = True


def body(text, first_indent=True):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    pf = p.paragraph_format
    pf.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
    pf.space_after = Pt(0)
    if first_indent:
        pf.first_line_indent = Cm(1.25)
    add_runs(p, text)
    return p


def longquote(text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    pf = p.paragraph_format
    pf.left_indent = Cm(4)
    pf.line_spacing_rule = WD_LINE_SPACING.SINGLE
    pf.space_before = Pt(6); pf.space_after = Pt(6)
    r = p.add_run(text)
    r.font.size = Pt(10)
    return p


def heading(text, level):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
    pf.space_before = Pt(12); pf.space_after = Pt(6)
    r = p.add_run(text)
    r.bold = True
    r.font.size = Pt(12)
    r.font.name = "Times New Roman"
    return p


def small_caption(text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    pf = p.paragraph_format
    pf.line_spacing_rule = WD_LINE_SPACING.SINGLE
    pf.space_after = Pt(0)
    r = p.add_run(text); r.font.size = Pt(10)
    return p


def centered_bold(text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    pf = p.paragraph_format
    pf.line_spacing_rule = WD_LINE_SPACING.SINGLE
    pf.space_before = Pt(6); pf.space_after = Pt(3)
    add_runs(p, text)
    return p


def make_table(rows):
    ncol = max(len(r) for r in rows)
    t = doc.add_table(rows=len(rows), cols=ncol)
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for ri, row in enumerate(rows):
        for ci in range(ncol):
            cell = t.cell(ri, ci)
            cell.paragraphs[0].text = ""
            p = cell.paragraphs[0]
            pf = p.paragraph_format
            pf.line_spacing_rule = WD_LINE_SPACING.SINGLE
            pf.space_after = Pt(0)
            txt = row[ci] if ci < len(row) else ""
            add_runs(p, txt)
            for run in p.runs:
                run.font.size = Pt(10)
                if ri == 0:
                    run.bold = True
            if ri == 0:
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    return t


title = ("Políticas Públicas e Sustentabilidade Social: um estudo comparativo entre os custos "
         "do Bolsa Família e o investimento em Educação Integral no Estado de Rondônia")
h = doc.add_paragraph(); h.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = h.add_run(title); r.bold = True; r.font.size = Pt(13)
sub = doc.add_paragraph(); sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = sub.add_run("João Pablo Claudino Lima")
r.font.size = Pt(12)
sub2 = doc.add_paragraph(); sub2.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = sub2.add_run("Versão para conferência — %s (Caps. 1 a 5 + Referências)" % DATA)
r.italic = True; r.font.size = Pt(11)
doc.add_paragraph()


def flush_table(buf):
    rows = []
    for ln in buf:
        if re.match(r"^\s*\|?\s*[-:]+\s*(\|\s*[-:]+\s*)+\|?\s*$", ln):
            continue
        cells = [c.strip() for c in ln.strip().strip('|').split('|')]
        rows.append(cells)
    if rows:
        make_table(rows)


for idx, (rel, is_chapter) in enumerate(FILES):
    path = os.path.join(BASE, rel.replace("/", os.sep))
    with open(path, encoding="utf-8") as f:
        lines = f.read().split("\n")
    if idx > 0:
        doc.add_page_break()
    tbuf = []
    for ln in lines:
        raw = ln.rstrip("\n")
        s = raw.strip()
        if s.startswith("|") and s.endswith("|"):
            tbuf.append(raw); continue
        elif tbuf:
            flush_table(tbuf); tbuf = []
        if s.startswith("<!--"):
            continue
        if s == "":
            continue
        if s.startswith("### "):
            heading(s[4:], 3)
        elif s.startswith("## "):
            heading(s[3:], 2)
        elif s.startswith("# "):
            heading(s[2:], 1)
        elif s.startswith(">"):
            longquote(s.lstrip(">").strip())
        elif s.startswith("**Quadro"):
            centered_bold(s)
        elif s.startswith("Fonte:") or s.startswith("Legenda:"):
            small_caption(s)
        else:
            fi = False if rel == "REFERENCIAS.md" else True
            body(s, first_indent=fi)
    if tbuf:
        flush_table(tbuf)

out = os.path.join(BASE, "dissertacao_para_conferencia_%s.docx" % DATA)
doc.save(out)
print("SALVO:", out)
