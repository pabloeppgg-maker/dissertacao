# -*- coding: utf-8 -*-
"""Converte o Projeto de Pesquisa (arquivo .md único) para .docx.

Trata: frontmatter YAML, títulos (#, ##), tabelas Markdown, negrito **..**,
listas (numeradas e com hífen), regras horizontais (---) e parágrafos.
Formatação: Times New Roman 12, entrelinha 1,5, justificado.

Uso: python scripts/md2docx_projeto.py "Projeto_pesquisa_cooperacao_SEDUC-GEI.md"
"""
import re, os, sys
from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = sys.argv[1] if len(sys.argv) > 1 else "Projeto_pesquisa_cooperacao_SEDUC-GEI.md"
src_path = os.path.join(BASE, src)
out_path = os.path.splitext(src_path)[0] + ".docx"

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


def body(text, first_indent=True, align=WD_ALIGN_PARAGRAPH.JUSTIFY):
    p = doc.add_paragraph()
    p.alignment = align
    pf = p.paragraph_format
    pf.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
    pf.space_after = Pt(0)
    if first_indent:
        pf.first_line_indent = Cm(1.25)
    add_runs(p, text)
    return p


def listitem(text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    pf = p.paragraph_format
    pf.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
    pf.left_indent = Cm(1.25)
    pf.space_after = Pt(0)
    add_runs(p, text)
    return p


def heading(text, level):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
    pf.space_before = Pt(12 if level > 1 else 6); pf.space_after = Pt(6)
    r = p.add_run(text)
    r.bold = True
    r.font.size = Pt(14 if level == 1 else 12)
    r.font.name = "Times New Roman"
    if level == 1:
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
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


def flush_table(buf):
    rows = []
    for ln in buf:
        if re.match(r"^\s*\|?\s*[-:]+\s*(\|\s*[-:]+\s*)+\|?\s*$", ln):
            continue
        cells = [c.strip() for c in ln.strip().strip('|').split('|')]
        rows.append(cells)
    if rows:
        make_table(rows)


with open(src_path, encoding="utf-8") as f:
    lines = f.read().split("\n")

# strip YAML frontmatter
in_fm = False
start = 0
if lines and lines[0].strip() == "---":
    in_fm = True
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            start = i + 1
            break
lines = lines[start:]

tbuf = []
for raw in lines:
    s = raw.strip()
    if s.startswith("|") and s.endswith("|"):
        tbuf.append(raw); continue
    elif tbuf:
        flush_table(tbuf); tbuf = []
    if s.startswith("<!--"):
        continue
    if s == "" or s == "---":
        continue
    if s.startswith("#### "):
        heading(s[5:], 3)
    elif s.startswith("### "):
        heading(s[4:], 3)
    elif s.startswith("## "):
        heading(s[3:], 2)
    elif s.startswith("# "):
        heading(s[2:], 1)
    elif re.match(r"^\d+\.\s+", s):
        listitem(s)
    elif s.startswith("- ") or s.startswith("* "):
        listitem("• " + s[2:])
    elif s.startswith("*") and s.endswith("*") and not s.startswith("**"):
        body(s.strip("*"), first_indent=False, align=WD_ALIGN_PARAGRAPH.LEFT)
    else:
        body(s)
if tbuf:
    flush_table(tbuf)

doc.save(out_path)
print("SALVO:", out_path)
