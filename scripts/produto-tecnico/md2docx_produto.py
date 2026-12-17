# -*- coding: utf-8 -*-
"""Gera o .docx do produto técnico a partir do .md, via pandoc + ajuste de forma.

O pandoc monta a estrutura (títulos, listas, tabelas, figuras, sumário) sobre o
abnt-reference.docx; o ajuste posterior aplica o padrão do orientador: Arial 12 no
corpo, tabelas abertas no padrão IBGE (fio acima e abaixo do cabeçalho e no fecho),
células em Arial 10 sem recuo, sumário em página própria.

Uso:  python md2docx_produto.py [caminho/do/relatorio.md]
      (sem argumento, usa relatorio-tecnico-gasto-educacao-integral.md desta pasta)
"""
import os, sys, glob, subprocess
from docx import Document
from docx.shared import Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

AQUI = os.path.dirname(os.path.abspath(__file__))
SRC = sys.argv[1] if len(sys.argv) > 1 else os.path.join(AQUI, "relatorio-tecnico-gasto-educacao-integral.md")
SRC = os.path.abspath(SRC)
PASTA = os.path.dirname(SRC)
OUT = os.path.splitext(SRC)[0] + ".docx"
DISSERTACAO = os.path.dirname(os.path.dirname(AQUI))   # raiz do projeto (scripts/produto-tecnico -> raiz)
REFDOC = os.path.join(DISSERTACAO, "abnt-reference.docx")
FONTE = "Arial"


def achar_pandoc():
    cand = glob.glob(os.path.expandvars(
        r"%LOCALAPPDATA%\Microsoft\WinGet\Packages\JohnMacFarlane.Pandoc*\pandoc-*\pandoc.exe"))
    return cand[0] if cand else "pandoc"


def fonte_do_estilo(estilo, tamanho=None):
    estilo.font.name = FONTE
    rpr = estilo.element.get_or_add_rPr()
    rf = rpr.find(qn("w:rFonts"))
    if rf is None:
        rf = OxmlElement("w:rFonts"); rpr.append(rf)
    for k in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        rf.set(qn(k), FONTE)
    for k in ("w:asciiTheme", "w:hAnsiTheme", "w:cstheme", "w:eastAsiaTheme"):
        if rf.get(qn(k)) is not None:
            del rf.attrib[qn(k)]
    if tamanho:
        estilo.font.size = tamanho


def fio(tcPr_pai, lado, sz=8):
    b = tcPr_pai.find(qn("w:tcBorders"))
    if b is None:
        b = OxmlElement("w:tcBorders"); tcPr_pai.append(b)
    e = OxmlElement("w:" + lado)
    e.set(qn("w:val"), "single"); e.set(qn("w:sz"), str(sz)); e.set(qn("w:color"), "000000")
    b.append(e)


def ajustar_tabela(t):
    tblPr = t._tbl.tblPr
    # largura total de 16 cm, distribuída pelo pandoc
    for el in tblPr.findall(qn("w:tblBorders")):
        tblPr.remove(el)
    n = len(t.rows)
    for i, row in enumerate(t.rows):
        for j, cell in enumerate(row.cells):
            tcPr = cell._tc.get_or_add_tcPr()
            for el in tcPr.findall(qn("w:tcBorders")):
                tcPr.remove(el)
            if i == 0:
                fio(tcPr, "top"); fio(tcPr, "bottom")
            if i == n - 1:
                fio(tcPr, "bottom")
            for p in cell.paragraphs:
                pf = p.paragraph_format
                pf.first_line_indent = Cm(0)
                pf.left_indent = Cm(0)
                pf.space_before = Pt(2); pf.space_after = Pt(2)
                pf.line_spacing = 1.0
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT
                if i == 0:
                    pf.keep_with_next = True
                for r in p.runs:
                    r.font.size = Pt(10); r.font.name = FONTE
                    if i == 0:
                        r.bold = True


def quebra_de_pagina_depois(el):
    p = OxmlElement("w:p"); r = OxmlElement("w:r"); br = OxmlElement("w:br")
    br.set(qn("w:type"), "page"); r.append(br); p.append(r)
    el.addnext(p)


def main():
    subprocess.run([achar_pandoc(), SRC, "-o", OUT, "--reference-doc=" + REFDOC,
                    "--resource-path=" + PASTA, "--toc", "--toc-depth=2",
                    "-M", "toc-title=SUMÁRIO"], check=True, cwd=PASTA)
    d = Document(OUT)

    for st in d.styles:
        try:
            fonte_do_estilo(st)
        except Exception:
            pass
    for nome in ("Normal", "Body Text", "First Paragraph", "Compact"):
        if nome in [s.name for s in d.styles]:
            d.styles[nome].font.size = Pt(12)
    for nome in ("Title", "Subtitle", "Author", "Date", "Abstract", "TOC Heading"):
        if nome in [s.name for s in d.styles]:
            s = d.styles[nome]
            s.font.color.rgb = RGBColor(0, 0, 0)
    if "Date" in [s.name for s in d.styles]:
        d.styles["Date"].font.all_caps = False
    if "Abstract" in [s.name for s in d.styles]:
        d.styles["Abstract"].font.size = Pt(11)
    if "TOC Heading" in [s.name for s in d.styles]:
        th = d.styles["TOC Heading"]
        th.font.bold = True; th.font.size = Pt(12)
        th.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER

    for t in d.tables:
        ajustar_tabela(t)

    # o pandoc escreve o rótulo "Abstract" antes do bloco da capa; não cabe aqui
    for p in list(d.paragraphs):
        if p.style.name == "AbstractTitle" or (p.text.strip() == "Abstract" and "bstract" in p.style.name):
            p._p.getparent().remove(p._p)

    # referências (NBR 6023): alinhadas à esquerda, espaço simples, linha em branco entre elas
    em_ref = False
    for p in d.paragraphs:
        if p.style.name.startswith("Heading"):
            em_ref = p.text.strip().upper() == "REFERÊNCIAS"
            continue
        if em_ref and p.text.strip():
            pf = p.paragraph_format
            pf.first_line_indent = Cm(0); pf.left_indent = Cm(0)
            pf.line_spacing = 1.0; pf.space_after = Pt(12)
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT

    # figuras centralizadas, sem recuo
    for p in d.paragraphs:
        if p._p.findall(".//" + qn("w:drawing")):
            p.paragraph_format.first_line_indent = Cm(0)
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        txt = p.text.strip()
        # título de tabela e de gráfico: acima, sem recuo, espaço simples
        if txt.startswith(("Tabela ", "Gráfico ", "Quadro ")) and " — " in txt[:14]:
            p.paragraph_format.first_line_indent = Cm(0)
            p.paragraph_format.space_before = Pt(6)
            p.paragraph_format.keep_with_next = True
            p.paragraph_format.line_spacing = 1.0
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            for r in p.runs:
                r.font.size = Pt(10)
        # fonte e nota de tabela/gráfico: Arial 10, sem recuo
        if txt.startswith(("Fonte: ", "Nota: ")):
            p.paragraph_format.first_line_indent = Cm(0)
            p.paragraph_format.line_spacing = 1.0
            p.paragraph_format.space_after = Pt(10)
            for r in p.runs:
                r.font.size = Pt(10)

    # capa e sumário em páginas próprias
    body = d.element.body
    sdt = body.find(qn("w:sdt"))
    if sdt is not None:
        quebra_de_pagina_depois(sdt)
        ant = sdt.getprevious()
        if ant is not None:
            quebra_de_pagina_depois(ant)

    d.save(OUT)

    # atualiza o sumário no Word (instância própria, não a do autor)
    try:
        import win32com.client as w
        app = w.DispatchEx("Word.Application"); app.Visible = False
        doc = app.Documents.Open(OUT)
        for toc in doc.TablesOfContents:
            toc.Update()
        doc.Save()
        doc.SaveAs2(os.path.splitext(OUT)[0] + "_previa.pdf", FileFormat=17)
        paginas = doc.ComputeStatistics(2)
        doc.Close(0); app.Quit()
        print("páginas:", paginas)
    except Exception as e:
        print("sumário não atualizado no Word:", e)
    print("gerado:", OUT)


if __name__ == "__main__":
    main()
