# -*- coding: utf-8 -*-
"""Gera o .docx de conferência a partir dos .md de capitulos/.

Substitui o pandoc (não disponível nesta máquina). Formatação conforme
orientação de 01/09/2026: Arial 12 no corpo, 11 na citação longa, 10 na nota
de rodapé; margens 3 cm (superior/esquerda) e 2 cm (inferior/direita);
entrelinha 1,5, justificado, recuo de 1,25 cm na primeira linha; citação longa
com recuo de 4 cm e espaço simples; quadros como tabela.

Monta também os elementos pré-textuais (NBR 14724), no formato do modelo que o
orientador enviou em 08/09/2026 (`Elementos Pré-textuais - Antônio Lemos Régis
2026.pdf`): capa, folha de rosto, folha de aprovação, dedicatória, agradecimentos
e epígrafe (estes três só se houver texto no .md), resumo, resumen, abstract,
listas de quadros, gráficos e tabelas, lista de siglas e sumário. O texto redigido
vem de capitulos/00-pre-textuais.md; as listas são extraídas das legendas.

O sumário E AS LISTAS são MANUAIS, em tabelas de três colunas (pedido do
orientador em 15/09/2026), com os números de página já escritos (o
orientador recusou o campo TOC em 07/09/2026). Depois de editar os capítulos,
reapure as páginas com `python scripts/paginar_sumario.py`, que mede tudo no
Word e regera o arquivo. Não resta nenhum campo a atualizar no Word.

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

TITULO = ("POLÍTICAS PÚBLICAS E SUSTENTABILIDADE SOCIAL: UMA ANÁLISE COMPARATIVA "
          "DA INTERVENÇÃO DO ESTADO E DO GASTO PÚBLICO NO BOLSA FAMÍLIA E NA "
          "EDUCAÇÃO INTEGRAL EM RONDÔNIA")
AUTOR = "JOÃO PABLO CLAUDINO LIMA"
INSTITUICAO = "FUNDAÇÃO UNIVERSIDADE FEDERAL DE RONDÔNIA"
PROGRAMA = "PROGRAMA DE PÓS-GRADUAÇÃO EM POLÍTICAS PÚBLICAS"
FACULDADE = "FACULDADE DE CIÊNCIAS HUMANAS"
CURSO = "CURSO DE CIÊNCIAS SOCIAIS"
ORIENTADOR = "Prof. Dr. Antônio Carlos Maciel"
AREA = "Ciência Política"
LINHA = "Políticas públicas, indicadores e desigualdades sociais"
LOCAL = "Porto Velho – Rondônia"      # caixa baixa: edição do orientador em 15/09/2026
MESTRADO = "MESTRADO PROFISSIONAL"      # linha acrescentada por ele na capa
ANO = "2026"

# Logos do topo da capa, 4 cm de largura cada (medida tirada do .docx do autor).
# Os dois logos ficam lado a lado no CABEÇALHO da seção da capa, como o
# orientador arrumou na versão de 15/09/2026: UNIR à esquerda (4,5 cm) e PPGPP
# à direita (4,0 cm), na mesma linha. Larguras e alturas medidas no .docx dele
# (a da UNIR vem esticada em relação ao PNG, como no arquivo dele).
LOGOS = (("imagens/logo-unir.png", 4.47, 1.46), ("imagens/logo-ppgpp.png", 4.0, 1.64))

# O texto vai à banca como QUALIFICAÇÃO, não como defesa final (decisão de 07/09/2026).
NATUREZA = ("como requisito parcial para qualificação ao título de Mestre "
            "em Políticas Públicas")

# Folha de aprovação no formato do modelo do orientador: "Nome – INSTITUIÇÃO
# (PROGRAMA)" na linha de assinatura e a função na linha de baixo.
BANCA = [(ORIENTADOR, "UNIR (PPGPP)", "Orientador e Presidente da banca"),
         ("Prof. Dr. Tomás Daniel Menéndez Rodríguez", "UNIR (PPGPP)", "Membro Titular"),
         ("Prof. Dr. Evaldo Piolli", "UNICAMP (PPGE)", "Membro Titular"),
         ("Profa. Dra. Maria Berenice Alho da Costa Tourinho", "UNIR (PPGPP)",
          "Membro Suplente"),
         ("Profa. Dra. Mara Regina Martins Jacomeli", "UNICAMP (PPGE)", "Membro Suplente")]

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


def bordas(el_pai, tag, lados):
    """Define as bordas de uma tabela (tblBorders) ou célula (tcBorders): simples ou nil."""
    b = OxmlElement(tag)
    for lado, simples in lados:
        e = OxmlElement('w:' + lado)
        e.set(qn('w:val'), 'single' if simples else 'nil')
        if simples:
            e.set(qn('w:sz'), '8'); e.set(qn('w:space'), '0'); e.set(qn('w:color'), 'auto')
        b.append(e)
    el_pai.append(b)


def tabela_aberta(t):
    """Tabela no padrão IBGE (Normas de apresentação tabular): traço acima e abaixo
    da tabela e sob o cabeçalho, sem traços verticais nas laterais nem entre colunas.
    É o que distingue Tabela (dado numérico, aberta) de Quadro (textual, fechado)."""
    tblPr = t._tbl.tblPr
    bordas(tblPr, 'w:tblBorders', [('top', True), ('left', False), ('bottom', True),
                                   ('right', False), ('insideH', False), ('insideV', False)])
    for cell in t.rows[0].cells:
        bordas(cell._tc.get_or_add_tcPr(), 'w:tcBorders', [('bottom', True)])


def make_table(rows, com_borda=True, aberta=False):
    ncol = max(len(r) for r in rows)
    t = doc.add_table(rows=len(rows), cols=ncol)
    if com_borda:
        t.style = "Table Grid"
        if aberta:
            tabela_aberta(t)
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
    if com_borda:   # Quadros e Tabelas: colunas proporcionais ao texto (Tabela 3 e Apêndice B, 24/11)
        larguras_do_quadro(t, rows, ncol)
    return t


def larguras_do_quadro(t, rows, ncol, total_cm=16.0):
    """Quadro textual: larguras proporcionais ao texto de cada coluna.

    Com colunas iguais, o Word quebrava palavras no meio ("Financiament-o") e o
    Quadro 2 se estendia por três páginas. Cada coluna recebe ao menos a largura
    da sua palavra mais longa; o restante da área útil (16 cm) é repartido
    conforme o volume de texto da coluna.
    """
    CM_POR_CARACTERE = 0.18          # corpo 10 pt, Arial: largura média de caractere
    minimo, volume = [], []
    for ci in range(ncol):
        textos = [r[ci] if ci < len(r) else "" for r in rows]
        palavra = max((len(w) for tx in textos for w in re.sub(r"\*", "", tx).split()), default=4)
        minimo.append(palavra * CM_POR_CARACTERE + 0.45)   # + margens internas da célula
        volume.append(sum(len(tx) for tx in textos[1:]) or 1)
    sobra = max(total_cm - sum(minimo), 0)
    larguras = [m + sobra * v / sum(volume) for m, v in zip(minimo, volume)]
    escala = total_cm / sum(larguras)
    t.autofit = False
    # A grade (w:gridCol) é o que Word e LibreOffice respeitam; a largura da
    # célula (w:tcW) sozinha não basta.
    for ci, (col, w) in enumerate(zip(t._tbl.tblGrid.findall(qn('w:gridCol')), larguras)):
        col.set(qn('w:w'), str(int(w * escala * 567)))   # 1 cm = 567 twips
        for cell in t.columns[ci].cells:
            cell.width = Cm(w * escala)


def flush_table(buf, com_borda=True, aberta=False):
    rows = []
    for ln in buf:
        if re.match(r"^\s*\|?\s*[-:]+\s*(\|\s*[-:]+\s*)+\|?\s*$", ln):
            continue
        cells = [c.strip() for c in ln.strip().strip('|').split('|')]
        rows.append(cells)
    if rows:
        make_table(rows, com_borda=com_borda, aberta=aberta)


# ---------------------------------------------------------- pré-textuais ---

def ler_secoes(rel):
    """Divide um .md em {título da seção: [linhas]} pelos cabeçalhos de nível 2."""
    path = os.path.join(BASE, rel.replace("/", os.sep))
    secoes, atual = {}, None
    with open(path, encoding="utf-8") as f:
        # Comentários HTML, inclusive os de várias linhas, não vão para o .docx.
        conteudo = re.sub(r"<!--.*?-->", "", f.read(), flags=re.S)
        for ln in conteudo.split("\n"):
            s = ln.strip()
            if s.startswith("## "):
                atual = s[3:].strip()
                secoes[atual] = []
            elif atual is not None:
                secoes[atual].append(ln)
    return secoes


TIPOS_DE_LEGENDA = ("Quadro", "Gráfico", "Figura", "Tabela")
RE_LEGENDA = re.compile(r"^((?:%s) +\d+)\s*[—–-]\s*(.*\S)\s*$" % "|".join(TIPOS_DE_LEGENDA))


def legendas_dos_capitulos():
    """Extrai as legendas na ordem do texto, agrupadas por tipo.

    Devolve {tipo: [(rótulo, título)]}, p.ex. {"Gráfico": [("Gráfico 1", "Valor
    real transferido...")]}. O rótulo é a chave usada por paginar_sumario.py.
    """
    por_tipo = {t: [] for t in TIPOS_DE_LEGENDA}
    for rel, _ in FILES:
        path = os.path.join(BASE, rel.replace("/", os.sep))
        if not os.path.exists(path):
            continue
        with open(path, encoding="utf-8") as f:
            for ln in f:
                s_ = ln.strip()
                if not (s_.startswith("**") and s_.endswith("**")):
                    continue
                m = RE_LEGENDA.match(s_[2:-2].strip())
                if not m:
                    continue
                rotulo = re.sub(r"\s+", " ", m.group(1))
                por_tipo[rotulo.split()[0]].append((rotulo, m.group(2)))
    return por_tipo


def logos_no_cabecalho(section):
    """Uma linha no cabeçalho da capa com os dois logos: o primeiro na margem
    esquerda e o segundo levado por tabulação até 9,5 cm, reproduzindo a
    disposição do orientador (ele usou espaços; a tabulação dá o mesmo
    resultado sem depender da fonte)."""
    section.header.is_linked_to_previous = False
    par = section.header.paragraphs[0]
    par.alignment = WD_ALIGN_PARAGRAPH.LEFT
    par.paragraph_format.space_after = Pt(0)
    par.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
    # posições medidas no .docx dele: UNIR a 0,7 cm da margem, PPGPP a 10,2 cm
    par.paragraph_format.tab_stops.add_tab_stop(Cm(0.7), WD_TAB_ALIGNMENT.LEFT)
    par.paragraph_format.tab_stops.add_tab_stop(Cm(10.2), WD_TAB_ALIGNMENT.LEFT)
    # o estilo "Header" traz tabulações próprias (centro 8,26 cm; direita 16,51 cm)
    # que capturariam o 2º tab; anulam-se aqui
    for pos in (8.26, 16.51):
        par.paragraph_format.tab_stops.add_tab_stop(Cm(pos), WD_TAB_ALIGNMENT.CLEAR)
    for rel, largura, altura in LOGOS:
        caminho = os.path.join(BASE, rel.replace("/", os.sep))
        if not os.path.exists(caminho):
            print("  AVISO: logo ausente ->", caminho)
            continue
        par.add_run("\t")
        par.add_run().add_picture(caminho, width=Cm(largura), height=Cm(altura))
    # o cabeçalho começa mais alto (1,25 cm) para os logos caberem na margem
    # superior de 3 cm sem empurrar o texto da capa
    section.header_distance = Cm(1.25)


def capa():
    logos_no_cabecalho(doc.sections[0])
    vazio(2)
    centralizado(INSTITUICAO, negrito=True)
    centralizado(FACULDADE, negrito=True)
    centralizado(CURSO, negrito=True)
    centralizado(PROGRAMA, negrito=True)
    centralizado(MESTRADO, negrito=True)
    vazio(6)
    centralizado(AUTOR, negrito=True)
    vazio(6)
    p = centralizado(TITULO, negrito=True)
    p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
    vazio(10)
    centralizado(LOCAL, negrito=True)
    centralizado(ANO, negrito=True)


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
    """Formato do modelo do orientador: nota de natureza, "Conceito", "Data de
    aprovação" e, para cada membro, linha de assinatura, nome com vínculo e a
    função na linha de baixo."""
    centralizado(AUTOR, negrito=True)
    vazio(2)
    p = centralizado(TITULO, negrito=True)
    p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
    vazio(2)

    nota = ("Dissertação apresentada ao Programa de Pós-Graduação em Políticas "
            "Públicas (PPGPP) da Fundação Universidade Federal de Rondônia "
            "(UNIR), " + NATUREZA + ".")
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.left_indent = Cm(8)
    p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
    p.add_run(nota)
    vazio(2)

    for texto in ("Conceito: ____________________",
                  "Data de aprovação: ______/______/______"):
        p = doc.add_paragraph()
        p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
        p.paragraph_format.space_after = Pt(0)
        p.add_run(texto)
    vazio(2)

    for nome, vinculo, funcao in BANCA:
        centralizado("_" * 50)
        centralizado("%s – %s" % (nome, vinculo))
        centralizado(funcao, espaco_depois=20)


def bloco_no_pe_da_pagina(linhas):
    """Dedicatória e epígrafe: bloco recuado à direita, no terço inferior da
    folha, como no modelo. O texto vem do .md em um ou mais parágrafos."""
    primeiro = True
    for ln in linhas:
        s_ = ln.strip()
        if s_ == "" or s_.startswith("<!--"):
            continue
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        pf = p.paragraph_format
        pf.left_indent = Cm(8)
        pf.line_spacing_rule = WD_LINE_SPACING.SINGLE
        pf.space_after = Pt(6)
        if primeiro:
            pf.space_before = Cm(16)
            primeiro = False
        add_runs(p, s_)


def tem_texto(linhas):
    return any(ln.strip() and not ln.strip().startswith("<!--") for ln in linhas)


def renderizar_pre_textual(linhas, simples=False):
    """Corpo de um elemento pré-textual: sem recuo de primeira linha.

    simples=True (resumo, resumen, abstract): espaço simples, como no modelo do
    orientador (Régis, 2026, p. 7), para que cada um caiba em uma página
    (item 19 do arquivo Ajustes, 04/12/2026); linha em branco antes das
    palavras-chave.
    """
    tbuf = []
    for ln in linhas:
        s = ln.strip()
        if s.startswith("|") and s.endswith("|"):
            tbuf.append(ln); continue
        elif tbuf:
            flush_table(tbuf, com_borda=False); tbuf = []
        if s == "" or s.startswith("<!--"):
            continue
        p = body(s, first_indent=False)
        if simples:
            p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
            if re.match(r"\**(Palavras-chave|Palabras clave|Keywords)", s, re.I):
                p.paragraph_format.space_before = Pt(12)
    if tbuf:
        flush_table(tbuf, com_borda=False)


def tabela_de_indice(linhas, largura_num):
    """Sumário e listas como TABELA de três colunas, sem bordas, como o
    orientador pediu em 15/09/2026: número/rótulo | título | página.

    O título recebe uma tabulação à direita com preenchimento pontilhado, de
    modo que os pontos vão do fim do texto até a borda da célula, como no
    modelo (Régis, 2026). A página fica em célula própria, encostada à
    direita; por isso trocar "00" pelo número real nunca muda a quebra de
    linha de um título, e a paginação medida pelo paginar_sumario.py vale.

    `linhas`: tuplas (numero, titulo, pagina, negrito).
    """
    larg_pag = Cm(1.3)
    larg_tit = Cm(16) - largura_num - larg_pag      # área útil de 16 cm
    t = doc.add_table(rows=len(linhas), cols=3)
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    # sem bordas e sem espaçamento interno lateral que "coma" a largura
    tblPr = t._tbl.tblPr
    borders = OxmlElement('w:tblBorders')
    for lado in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'):
        el = OxmlElement('w:' + lado); el.set(qn('w:val'), 'nil'); borders.append(el)
    tblPr.append(borders)
    for ri, (numero, titulo, pagina, negrito) in enumerate(linhas):
        celulas = t.rows[ri].cells
        for c, larg in zip(celulas, (largura_num, larg_tit, larg_pag)):
            c.width = larg
        for c, texto in zip(celulas, (numero, titulo, pagina)):
            par = c.paragraphs[0]
            pf = par.paragraph_format
            pf.line_spacing_rule = WD_LINE_SPACING.SINGLE
            pf.space_after = Pt(6)
            pf.space_before = Pt(0)
            r = par.add_run(texto)
            r.font.name = FONTE
            r.font.size = CORPO
            r.bold = negrito
        # pontilhado do fim do título até a borda da célula
        par = celulas[1].paragraphs[0]
        par.paragraph_format.tab_stops.add_tab_stop(larg_tit - Cm(0.2),
                                                    WD_TAB_ALIGNMENT.RIGHT,
                                                    WD_TAB_LEADER.DOTS)
        par.add_run("\t")
        celulas[2].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.RIGHT
    return t


def lista_manual(titulo, entradas, paginas):
    """Lista de quadros/gráficos/tabelas: tabela de três colunas (rótulo |
    título | página). As páginas vêm de paginas-sumario.json."""
    titulo_pre_textual(titulo)
    linhas = [(rotulo, texto, str(paginas.get(rotulo, "00")), False)
              for rotulo, texto in entradas]
    tabela_de_indice(linhas, Cm(2.7))          # cabe "Gráfico 10" numa linha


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
    """Sumário manual (NBR 6027) em tabela de três colunas: número | título |
    página, como o orientador pediu (ele recusou o campo TOC do Word). Seções
    primária e secundária em negrito; terciária sem, como no modelo.
    """
    titulo_pre_textual("Sumário")
    linhas = []
    for numero, texto, nivel in titulos_dos_capitulos():
        pagina = str(paginas.get(numero or texto, "00"))
        linhas.append((numero, texto, pagina, nivel <= 2))
    tabela_de_indice(linhas, Cm(1.6))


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
legendas = legendas_dos_capitulos()
paginas = paginas_do_sumario()

folha_de_rosto()
doc.add_page_break()
folha_de_aprovacao()

# Dedicatória, agradecimentos e epígrafe são opcionais (NBR 14724) e só entram
# quando o .md traz texto na seção correspondente.
if tem_texto(secoes.get("DEDICATÓRIA", [])):
    doc.add_page_break()
    bloco_no_pe_da_pagina(secoes["DEDICATÓRIA"])
if tem_texto(secoes.get("AGRADECIMENTOS", [])):
    doc.add_page_break()
    titulo_pre_textual("Agradecimentos")
    renderizar_pre_textual(secoes["AGRADECIMENTOS"])
if tem_texto(secoes.get("EPÍGRAFE", [])):
    doc.add_page_break()
    bloco_no_pe_da_pagina(secoes["EPÍGRAFE"])

for nome in ("RESUMO", "RESUMEN", "ABSTRACT"):
    doc.add_page_break()
    titulo_pre_textual(nome)
    renderizar_pre_textual(secoes.get(nome, []), simples=True)

# Listas separadas por tipo, como no modelo; um tipo sem entradas não gera lista.
for tipo, titulo in (("Quadro", "Lista de quadros"), ("Gráfico", "Lista de gráficos"),
                     ("Figura", "Lista de figuras"), ("Tabela", "Lista de tabelas")):
    if legendas[tipo]:
        doc.add_page_break()
        lista_manual(titulo, legendas[tipo], paginas)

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
    # sugestão da banca (A2): capítulo continua após o anterior; só Referências e Apêndices abrem página
    if rel in ("REFERENCIAS.md", "APENDICES.md"):
        doc.add_page_break()
    tbuf = []
    legenda = None   # "Tabela" abre a tabela no padrão IBGE; "Quadro" mantém a grade
    for ln in lines:
        raw = ln.rstrip("\n")
        s = raw.strip()
        if s.startswith("|") and s.endswith("|"):
            tbuf.append(raw); continue
        elif tbuf:
            flush_table(tbuf, aberta=(legenda == "Tabela")); tbuf = []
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
            legenda = "Tabela"
            centered_bold(s, estilo="Legenda-Tabela").paragraph_format.keep_with_next = True
        elif re.match(r"^\*\*(Quadro|Gráfico|Figura)\b", s):
            legenda = re.match(r"^\*\*(\w+)", s).group(1)
            # legenda presa à ilustração: não fica sozinha no pé da página
            centered_bold(s, estilo="Legenda-Ilustracao").paragraph_format.keep_with_next = True
        elif s.startswith(("Fonte:", "Legenda:", "Nota:")):
            small_caption(s)
        else:
            fi = False if rel == "REFERENCIAS.md" else True
            body(s, first_indent=fi)
    if tbuf:
        flush_table(tbuf, aberta=(legenda == "Tabela"))

out = os.path.join(BASE, "dissertacao_sugestao_banca_%s.docx" % DATA)
doc.save(out)
print("SALVO:", out)
print("Sumário e listas manuais já paginados; nada a atualizar no Word.")
