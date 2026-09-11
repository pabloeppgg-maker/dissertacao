# -*- coding: utf-8 -*-
"""Gera o .docx de conferência a partir dos .md de capitulos/.

Substitui o pandoc (não disponível nesta máquina). Formatação conforme
orientação de 01/09/2026: Arial 12 no corpo, 11 na citação longa, 10 na nota
de rodapé; margens 3 cm (superior/esquerda) e 2 cm (inferior/direita);
entrelinha 1,5, justificado, recuo de 1,25 cm na primeira linha; citação longa
com recuo de 4 cm e espaço simples; quadros como tabela.

Monta também os elementos pré-textuais (NBR 14724): capa, folha de rosto,
folha de aprovação, resumo, abstract, listas e sumário. O texto do resumo, do
abstract e da lista de siglas vem de capitulos/00-pre-textuais.md; as listas de
ilustrações e de tabelas são extraídas das legendas dos capítulos.

O sumário é MANUAL, com os números de página já escritos (o orientador recusou o
campo TOC em 07/09/2026). Depois de editar os capítulos, reapure as páginas com
`python scripts/paginar_sumario.py`, que mede tudo no Word e regera o arquivo.
As listas de ilustrações e tabelas continuam sendo campos: Ctrl+A e F9 no Word.

Uso:  python scripts/md2docx.py [AAAA-MM-DD]
      (sem argumento, usa a data de hoje no nome do arquivo de saída)
"""
import re, os, sys, json, datetime, urllib.parse
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING, WD_BREAK
from docx.enum.text import WD_TAB_ALIGNMENT, WD_TAB_LEADER
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DATA = sys.argv[1] if len(sys.argv) > 1 else datetime.date.today().isoformat()

FONTE = "Arial"
CORPO = Pt(12)
CITACAO = Pt(11)
RODAPE = Pt(10)

TITULO = ("POLÍTICAS PÚBLICAS E SUSTENTABILIDADE SOCIAL: UM ESTUDO COMPARATIVO "
          "ENTRE OS CUSTOS DO BOLSA FAMÍLIA E O INVESTIMENTO EM EDUCAÇÃO "
          "INTEGRAL NO ESTADO DE RONDÔNIA")
AUTOR = "JOÃO PABLO CLAUDINO LIMA"
INSTITUICAO = "FUNDAÇÃO UNIVERSIDADE FEDERAL DE RONDÔNIA"
PROGRAMA = "PROGRAMA DE PÓS-GRADUAÇÃO EM POLÍTICAS PÚBLICAS"
FACULDADE = "FACULDADE DE CIÊNCIAS HUMANAS"
CURSO = "CURSO DE CIÊNCIAS SOCIAIS"
ORIENTADOR = "Prof. Dr. Antônio Carlos Maciel"
AREA = "Ciência Política"
LINHA = "Políticas públicas, indicadores e desigualdades sociais"
LOCAL = "PORTO VELHO – RONDÔNIA"
ANO = "2026"

# Logos do topo da capa, 4 cm de largura cada (medida tirada do .docx do autor).
LOGOS = ("imagens/logo-unir.png", "imagens/logo-ppgpp.png")

# O texto vai à banca como QUALIFICAÇÃO, não como defesa final (decisão de 07/09/2026).
NATUREZA = ("como requisito parcial para qualificação ao título de Mestre "
            "em Políticas Públicas")

BANCA = [(ORIENTADOR + " (Orientador)", "PPGPP/UNIR"),
         ("Prof. Dr. Tomas Daniel Menendez Rodriguez (Membro Interno)", "PPGPP/UNIR"),
         ("Prof. Dr. Evaldo Piolli (Membro Externo)", "PPGE/UNICAMP"),
         ("Profa. Dra. Maria Berenice Alho da Costa Tourinho (Membro Interno Suplente)",
          "PPGPP/UNIR"),
         ("Profa. Dra. Mara Regina Martins Jacomeli (Membro Externo Suplente)",
          "PPGE/UNICAMP")]

PRE_TEXTUAIS = "capitulos/00-pre-textuais.md"

FILES = [
    ("capitulos/01-introducao.md", True),
    ("capitulos/02-politicas-publicas-natureza-do-estado.md", True),
    ("capitulos/03-sustentabilidade-social.md", True),
    ("capitulos/04-bolsa-familia-educacao-integral.md", True),
    ("capitulos/05-percurso-metodologico.md", True),
    ("capitulos/06-resultados.md", True),
    ("capitulos/07-consideracoes-finais.md", True),
    ("REFERENCIAS.md", False),
    ("APENDICES.md", True),
]

LARGURA_IMG = Cm(15.5)   # área útil com margens ABNT (esq. 3 cm, dir. 2 cm)

doc = Document()


# ----------------------------------------------------------------- estilos ---

def aplicar_fonte(estilo, tamanho):
    estilo.font.name = FONTE
    estilo.font.size = tamanho
    rpr = estilo.element.get_or_add_rPr()
    rf = rpr.find(qn('w:rFonts'))
    if rf is None:
        rf = OxmlElement('w:rFonts'); rpr.append(rf)
    for attr in ('w:ascii', 'w:hAnsi', 'w:cs'):
        rf.set(qn(attr), FONTE)


aplicar_fonte(doc.styles["Normal"], CORPO)

for nome in ("Footnote Text", "footnote text"):
    try:
        aplicar_fonte(doc.styles[nome], RODAPE)
        break
    except KeyError:
        continue

# Os títulos usam os estilos internos do Word para que o campo do sumário os
# reconheça; a aparência é reajustada para o padrão do texto (Arial 12, preto).
for nivel in (1, 2, 3):
    est = doc.styles["Heading %d" % nivel]
    aplicar_fonte(est, CORPO)
    est.font.bold = True
    est.font.italic = False
    est.font.color.rgb = RGBColor(0, 0, 0)

# Estilos das legendas: dão ao Word a âncora para montar as listas.
for nome in ("Legenda-Ilustracao", "Legenda-Tabela"):
    est = doc.styles.add_style(nome, 1)   # 1 = WD_STYLE_TYPE.PARAGRAPH
    est.base_style = doc.styles["Normal"]
    aplicar_fonte(est, RODAPE)
    est.font.bold = True
    est.quick_style = False


def margens_abnt(section):
    section.page_width = Cm(21)
    section.page_height = Cm(29.7)
    section.top_margin = Cm(3)
    section.left_margin = Cm(3)
    section.bottom_margin = Cm(2)
    section.right_margin = Cm(2)
    section.header_distance = Cm(2)
    section.footer_distance = Cm(1.25)


def iniciar_numeracao(section, valor):
    """Faz a seção reiniciar a contagem de páginas em `valor`."""
    sectPr = section._sectPr
    pg = sectPr.find(qn('w:pgNumType'))
    if pg is None:
        pg = OxmlElement('w:pgNumType'); sectPr.append(pg)
    pg.set(qn('w:start'), str(valor))


def continuar_numeracao(section):
    """Remove o reinício de contagem herdado da seção anterior.

    `add_section` clona o sectPr precedente, de modo que a parte textual herdava
    o w:start=1 dos pré-textuais e recomeçava a numeração em 1.
    """
    sectPr = section._sectPr
    pg = sectPr.find(qn('w:pgNumType'))
    if pg is not None:
        sectPr.remove(pg)


def campo(par, codigo, provisorio):
    """Insere um campo do Word (PAGE, TOC) que será calculado na abertura."""
    r = par.add_run()
    ini = OxmlElement('w:fldChar'); ini.set(qn('w:fldCharType'), 'begin')
    instr = OxmlElement('w:instrText'); instr.set(qn('xml:space'), 'preserve')
    instr.text = codigo
    sep = OxmlElement('w:fldChar'); sep.set(qn('w:fldCharType'), 'separate')
    for el in (ini, instr, sep):
        r._r.append(el)
    par.add_run(provisorio)
    fim = OxmlElement('w:fldChar'); fim.set(qn('w:fldCharType'), 'end')
    par.add_run()._r.append(fim)


def numerar_paginas(section):
    section.header.is_linked_to_previous = False
    p = section.header.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p.paragraph_format.space_after = Pt(0)
    campo(p, ' PAGE ', '1')
    for run in p.runs:
        run.font.name = FONTE
        run.font.size = RODAPE


# ------------------------------------------------------------- parágrafos ---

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
    r.font.size = CITACAO
    return p


def heading(text, level):
    p = doc.add_paragraph(style="Heading %d" % min(level, 3))
    pf = p.paragraph_format
    pf.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
    pf.space_before = Pt(12); pf.space_after = Pt(6)
    pf.keep_with_next = True
    p.add_run(text)
    return p


def small_caption(text, estilo=None):
    p = doc.add_paragraph(style=estilo) if estilo else doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    pf = p.paragraph_format
    pf.line_spacing_rule = WD_LINE_SPACING.SINGLE
    pf.space_after = Pt(0)
    r = p.add_run(text); r.font.size = RODAPE
    return p


def centered_bold(text, estilo=None):
    p = doc.add_paragraph(style=estilo) if estilo else doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    pf = p.paragraph_format
    pf.line_spacing_rule = WD_LINE_SPACING.SINGLE
    pf.space_before = Pt(6); pf.space_after = Pt(3)
    add_runs(p, text)
    return p


def centralizado(text, tamanho=CORPO, negrito=False, espaco_depois=0):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    pf = p.paragraph_format
    pf.line_spacing_rule = WD_LINE_SPACING.SINGLE
    pf.space_after = Pt(espaco_depois)
    r = p.add_run(text); r.font.size = tamanho; r.bold = negrito
    return p


def vazio(n=1):
    for _ in range(n):
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE


def titulo_pre_textual(texto):
    """Título de elemento pré-textual: centralizado, maiúsculo, sem numeração."""
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    pf = p.paragraph_format
    pf.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
    pf.space_after = Pt(12)
    r = p.add_run(texto.upper()); r.bold = True
    return p


def imagem(caminho_md, origem_rel):
    """Insere a figura referenciada em markdown, resolvendo o caminho relativo
    a partir da pasta do arquivo que a cita."""
    rel = urllib.parse.unquote(caminho_md)
    base_dir = os.path.dirname(os.path.join(BASE, origem_rel.replace("/", os.sep)))
    caminho = os.path.normpath(os.path.join(base_dir, rel))
    if not os.path.exists(caminho):
        small_caption("[FIGURA NÃO ENCONTRADA: %s]" % rel)
        print("  AVISO: imagem ausente ->", caminho)
        return
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(3); p.paragraph_format.space_after = Pt(3)
    p.add_run().add_picture(caminho, width=LARGURA_IMG)
    print("  imagem embutida ->", os.path.basename(caminho))


def make_table(rows, com_borda=True):
    ncol = max(len(r) for r in rows)
    t = doc.add_table(rows=len(rows), cols=ncol)
    if com_borda:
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
                run.font.size = RODAPE
                if ri == 0 and com_borda:
                    run.bold = True
            if ri == 0 and com_borda:
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    return t


def flush_table(buf, com_borda=True):
    rows = []
    for ln in buf:
        if re.match(r"^\s*\|?\s*[-:]+\s*(\|\s*[-:]+\s*)+\|?\s*$", ln):
            continue
        cells = [c.strip() for c in ln.strip().strip('|').split('|')]
        rows.append(cells)
    if rows:
        make_table(rows, com_borda=com_borda)


# ---------------------------------------------------------- pré-textuais ---

def ler_secoes(rel):
    """Divide um .md em {título da seção: [linhas]} pelos cabeçalhos de nível 2."""
    path = os.path.join(BASE, rel.replace("/", os.sep))
    secoes, atual = {}, None
    with open(path, encoding="utf-8") as f:
        for ln in f.read().split("\n"):
            s = ln.strip()
            if s.startswith("## "):
                atual = s[3:].strip()
                secoes[atual] = []
            elif atual is not None:
                secoes[atual].append(ln)
    return secoes


def legendas_dos_capitulos():
    """Extrai as legendas de ilustrações e tabelas na ordem em que aparecem."""
    ilustracoes, tabelas = [], []
    for rel, _ in FILES:
        path = os.path.join(BASE, rel.replace("/", os.sep))
        if not os.path.exists(path):
            continue
        with open(path, encoding="utf-8") as f:
            for ln in f:
                m = re.match(r"^\*\*(Quadro|Tabela|Gráfico|Figura)\b(.*?)\*\*\s*$", ln.strip())
                if not m:
                    continue
                texto = (m.group(1) + m.group(2)).strip()
                (tabelas if m.group(1) == "Tabela" else ilustracoes).append(texto)
    return ilustracoes, tabelas


def logo(rel, largura_cm=4):
    caminho = os.path.join(BASE, rel.replace("/", os.sep))
    if not os.path.exists(caminho):
        print("  AVISO: logo ausente ->", caminho)
        return
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
    p.add_run().add_picture(caminho, width=Cm(largura_cm))


def capa():
    for rel in LOGOS:
        logo(rel)
    centralizado(INSTITUICAO, negrito=True)
    centralizado(FACULDADE, negrito=True)
    centralizado(CURSO, negrito=True)
    centralizado(PROGRAMA, negrito=True)
    vazio(6)
    centralizado(AUTOR, negrito=True)
    vazio(6)
    p = centralizado(TITULO, negrito=True)
    p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
    vazio(10)
    centralizado(LOCAL)
    centralizado(ANO)


def folha_de_rosto():
    centralizado(AUTOR, negrito=True)
    vazio(8)
    p = centralizado(TITULO, negrito=True)
    p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
    vazio(6)

    nota = ("Dissertação apresentada ao Programa de Pós-Graduação em Políticas "
            "Públicas (PPGPP) da Fundação Universidade Federal de Rondônia "
            "(UNIR), " + NATUREZA + ".")
    for texto in (nota, "Área de concentração: " + AREA,
                  "Linha de pesquisa: " + LINHA, "Orientador: " + ORIENTADOR):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        pf = p.paragraph_format
        pf.left_indent = Cm(8)
        pf.line_spacing_rule = WD_LINE_SPACING.SINGLE
        pf.space_after = Pt(6)
        p.add_run(texto)
    vazio(8)
    centralizado(LOCAL)
    centralizado(ANO)


def folha_de_aprovacao():
    centralizado(AUTOR, negrito=True)
    vazio(3)
    p = centralizado(TITULO, negrito=True)
    p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
    vazio(2)

    nota = ("Dissertação apresentada ao Programa de Pós-Graduação em Políticas "
            "Públicas (PPGPP) da Fundação Universidade Federal de Rondônia "
            "(UNIR), " + NATUREZA + ", aprovada pela banca examinadora "
            "constituída pelos seguintes membros:")
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.left_indent = Cm(8)
    p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
    p.add_run(nota)
    vazio(2)
    centralizado("Qualificação aprovada em ______ de __________________ de ______.")
    vazio(2)

    for nome, vinculo in BANCA:
        centralizado("_" * 45)
        centralizado(nome)
        centralizado(vinculo, espaco_depois=18)


def renderizar_pre_textual(linhas):
    """Corpo de um elemento pré-textual: sem recuo de primeira linha."""
    tbuf = []
    for ln in linhas:
        s = ln.strip()
        if s.startswith("|") and s.endswith("|"):
            tbuf.append(ln); continue
        elif tbuf:
            flush_table(tbuf, com_borda=False); tbuf = []
        if s == "" or s.startswith("<!--"):
            continue
        body(s, first_indent=False)
    if tbuf:
        flush_table(tbuf, com_borda=False)


def lista_por_campo(titulo, entradas, estilo):
    """Lista de ilustrações/tabelas: um campo TOC ancorado no estilo da legenda."""
    titulo_pre_textual(titulo)
    if not entradas:
        body("Não há entradas.", first_indent=False)
        return
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
    provisorio = "\n".join(entradas)
    campo(p, ' TOC \\h \\z \\t "%s;1" ' % estilo, provisorio)


def titulos_dos_capitulos():
    """Títulos numerados na ordem do texto, para montar o sumário à mão.

    Devolve tuplas (numero, titulo, nivel). Um título sem numeração, como
    'Referências', vem com numero vazio e entra no nível 1.
    """
    entradas = []
    for rel, _ in FILES:
        path = os.path.join(BASE, rel.replace("/", os.sep))
        if not os.path.exists(path):
            continue
        with open(path, encoding="utf-8") as f:
            for ln in f:
                m = re.match(r"^(#{1,3}) +(.*\S)\s*$", ln)
                if not m:
                    continue
                nivel = len(m.group(1))
                texto = m.group(2)
                mn = re.match(r"^(\d+(?:\.\d+)*) +(.*)$", texto)
                if mn:
                    entradas.append((mn.group(1), mn.group(2), nivel))
                else:
                    entradas.append(("", texto, 1))
    return entradas


def paginas_do_sumario():
    """Números de página apurados no Word por scripts/paginar_sumario.py.

    Sem o arquivo, o sumário sai com '00' no lugar da página: o texto e a
    quebra de linhas ficam idênticos, de modo que a paginação medida depois
    continua valendo.
    """
    caminho = os.path.join(BASE, "scripts", "paginas-sumario.json")
    if not os.path.exists(caminho):
        print("  AVISO: paginas-sumario.json ausente; sumário sai com '00'.")
        print("         Rode: python scripts/paginar_sumario.py")
        return {}
    with open(caminho, encoding="utf-8") as f:
        return json.load(f)


def sumario():
    """Sumário manual (NBR 6027), no formato do modelo enviado pelo orientador.

    Ele recusou o campo TOC do Word. Cada entrada é um parágrafo com recuo
    deslocado: o número na margem, o título recuado (e alinhado quando quebra
    em mais de uma linha) e a página encostada à direita por tabulação com
    preenchimento pontilhado. Seções primária e secundária em negrito;
    terciária sem negrito, como no modelo.
    """
    titulo_pre_textual("Sumário")
    paginas = paginas_do_sumario()
    recuo = Cm(1.6)          # onde começa o título
    direita = Cm(16)         # área útil: 21 - 3 (esq.) - 2 (dir.)

    for numero, texto, nivel in titulos_dos_capitulos():
        p = doc.add_paragraph()
        pf = p.paragraph_format
        pf.line_spacing_rule = WD_LINE_SPACING.SINGLE
        pf.space_after = Pt(6)
        if numero:
            pf.left_indent = recuo
            pf.first_line_indent = -recuo
            pf.tab_stops.add_tab_stop(recuo, WD_TAB_ALIGNMENT.LEFT)
        pf.tab_stops.add_tab_stop(direita, WD_TAB_ALIGNMENT.RIGHT,
                                  WD_TAB_LEADER.DOTS)
        pagina = str(paginas.get(numero or texto, "00"))
        # Seção sem número (Referências) começa na margem, sem a coluna vazia.
        corpo = "%s\t%s" % (numero, texto) if numero else texto
        r = p.add_run("%s\t%s" % (corpo, pagina))
        r.font.name = FONTE
        r.font.size = CORPO
        r.bold = nivel <= 2


# =========================================================== montagem ======

sec = doc.sections[0]
margens_abnt(sec)

# --- capa (não entra na contagem de páginas) ---
capa()

# --- demais pré-textuais: contagem começa na folha de rosto ---
sec = doc.add_section(WD_SECTION.NEW_PAGE)
margens_abnt(sec)
iniciar_numeracao(sec, 1)
sec.header.is_linked_to_previous = False   # contados, porém sem número visível

secoes = ler_secoes(PRE_TEXTUAIS)
ilustracoes, tabelas = legendas_dos_capitulos()

folha_de_rosto()
doc.add_page_break()
folha_de_aprovacao()

for nome in ("RESUMO", "RESUMEN", "ABSTRACT"):
    doc.add_page_break()
    titulo_pre_textual(nome)
    renderizar_pre_textual(secoes.get(nome, []))

doc.add_page_break()
lista_por_campo("Lista de ilustrações", ilustracoes, "Legenda-Ilustracao")
doc.add_page_break()
lista_por_campo("Lista de tabelas", tabelas, "Legenda-Tabela")

doc.add_page_break()
titulo_pre_textual("Lista de abreviaturas e siglas")
renderizar_pre_textual(secoes.get("LISTA DE ABREVIATURAS E SIGLAS", []))

doc.add_page_break()
sumario()

# --- parte textual: numeração visível a partir daqui ---
sec = doc.add_section(WD_SECTION.NEW_PAGE)
margens_abnt(sec)
continuar_numeracao(sec)
numerar_paginas(sec)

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
        m = re.match(r"^!\[[^\]]*\]\(([^)]+)\)$", s)
        if m:
            imagem(m.group(1), rel)
            continue
        if s.startswith("### "):
            heading(s[4:], 3)
        elif s.startswith("## "):
            heading(s[3:], 2)
        elif s.startswith("# "):
            heading(s[2:], 1)
        elif s.startswith(">"):
            longquote(s.lstrip(">").strip())
        elif re.match(r"^\*\*Tabela\b", s):
            centered_bold(s, estilo="Legenda-Tabela")
        elif re.match(r"^\*\*(Quadro|Gráfico|Figura)\b", s):
            centered_bold(s, estilo="Legenda-Ilustracao")
        elif s.startswith(("Fonte:", "Legenda:", "Nota:")):
            small_caption(s)
        else:
            fi = False if rel == "REFERENCIAS.md" else True
            body(s, first_indent=fi)
    if tbuf:
        flush_table(tbuf)

out = os.path.join(BASE, "dissertacao_para_conferencia_%s.docx" % DATA)
doc.save(out)
print("SALVO:", out)
print("Sumário manual já paginado. Abra no Word, Ctrl+A e F9 apenas para as "
      "listas de ilustrações e tabelas.")
