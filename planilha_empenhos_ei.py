# -*- coding: utf-8 -*-
"""Planilha analítica dos empenhos da SEDUC/RO ligados à educação integral.

Uma linha por nota de empenho captada pela regra de `regra_pei.py` (as duas
classes da leitura ampla, NÚCLEO e ESCOLA, mais as notas que o dicionário
captou e a regra EXCLUIU, para que a exclusão fique auditável). Mesma leitura,
mesma competência (mês da nota) e mesma deflação (IPCA, R$ de dez/2025) de
`serie_pei_deflacionada.py` (leitura da data centralizada em
`regra_pei.competencia()`), de modo que a soma da coluna de valor real bate com
a Tabela 4 do Cap. 6 em todos os exercícios.

Campos pedidos em 14/09/2026: valor, fonte, ano, palavra-chave e grau de
confiabilidade do contexto. O grau é atribuído por regra explícita (aba
"Critérios") a partir do que o histórico diz e do projeto-atividade em que a
nota foi empenhada; o julgamento manual da amostra de validação, quando existe,
entra em coluna própria.

Saída: Dados pesquisa/empenhos_educacao_integral.xlsx

Uso:  python planilha_empenhos_ei.py
"""
import glob
import json
import os
import re
import sys
import unicodedata
import urllib.request

import pandas as pd
from openpyxl import Workbook
from openpyxl.comments import Comment
from openpyxl.styles import Alignment, Font, PatternFill, Border, Side
from openpyxl.utils import get_column_letter

PROJ = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, PROJ)
DADOS = os.path.join(PROJ, "Dados pesquisa")
BASE = os.path.join(DADOS, "dados_empenho_seduc")
SAIDA = os.path.join(DADOS, "empenhos_educacao_integral.xlsx")

from regra_pei import (classificar, normalizar, competencia, DICIONARIO, REPASSE_ORDINARIO,
                       FORA_DA_REDE, NE_REDE_GERAL, PA_NUCLEO)

COLS = ["unidadeGestora", "unidade", "despesa", "empenho", "dataNE", "modEmpenho", "fu", "sfu",
        "prog", "PA", "noMes", "ateoMes", "tipAdmin", "tipodePoder01", "empenhado", "reforco",
        "anulacao", "saldoEmpenho", "empenhosaLiquidar", "liquidadosaPagar",
        "pagamentosdoExercicio", "emLiquidacao", "totalaPagar", "liquidadonoExercicio",
        "Ano", "anoId", "fonte", "Mes", "AteMes", "historico"]
USE = ["PA", "empenho", "dataNE", "despesa", "empenhado", "reforco", "anulacao", "Ano", "Mes",
       "fonte", "historico"]

# Origem da fonte: mesma tabela conservadora de tabelas_pei_cap6.py
FEDERAL = {"118000000", "1569000001", "2569000001", "221101087", "621101087"}
ESTADUAL = {"100001005", "100001020", "100001024", "112000000",
            "1500000001", "1500001001", "2500001001"}

# Marcadores do dicionário, do mais específico (nome próprio do programa) ao
# genérico. A ordem define a "palavra-chave principal" da nota.
MARCADORES = [
    ("NOVO TEMPO", r"NOVO ?TEMPO", "nome próprio"),
    ("PENT", r"\bPENT\b", "nome próprio"),
    ("GIEI", r"\bGIEI\b", "nome próprio"),
    ("PEI", r"\bPEI\b", "nome próprio"),
    ("EEEMTI", r"EEEMTI", "nome próprio"),
    ("ESCOLA DA ESCOLHA", r"ESCOLA DA ESCOLHA", "nome próprio"),
    ("EDUCAÇÃO INTEGRAL", r"EDUCA\w{0,4} INTEGRAL|EDUAC\w* INTEGRAL", "genérico"),
    ("ENSINO INTEGRAL", r"ENSINO INTEGRAL", "genérico"),
    ("TEMPO INTEGRAL", r"TEMPO INTEGRAL", "genérico"),
]
# Termos correlatos ao modelo pedagógico: não bastam para classificar, mas
# reforçam o contexto de uma nota captada só pelo projeto-atividade.
CORRELATOS = (r"PROTAGONISMO|PROJETO DE VIDA|TUTORIA|ELETIVA|NIVELAMENTO|ESTUDO ORIENTADO|"
              r"GUIAS? DE APRENDIZAGEM|SOCIOEMOCIONA|\bEMTI\b|INTEGRAL")

# Natureza do objeto, pela palavra do histórico (só descreve; não classifica)
NATUREZA = [
    ("Gratificação (folha)", r"GRATIFICA"),
    ("Repasse ordinário", REPASSE_ORDINARIO),
    ("Formação/capacitação", r"FORMA[CÇ]A?O|CAPACITA|CURSO|OFICINA|SEMIN[AÁ]RIO"),
    ("Diárias/passagens/hospedagem", r"DI[AÁ]RIA|PASSAGE|HOSPEDAGEM|ALIMENTA[CÇ]A?O E HOSPEDAGEM"),
    ("Mobiliário/equipamento", r"MOBILI|EQUIPAMENTO|MICROCOMPUTADOR|COMPUTADOR|MONITOR|BEBEDOURO|"
                               r"AR CONDICIONADO|NOTEBOOK|IMPRESSORA|CONJUNTO ALUNO"),
    ("Material de consumo", r"MATERIAL|G[EÊ]NERO|EXPEDIENTE|KIT"),
    ("Obra/reforma", r"OBRA|REFORMA|CONSTRU|AMPLIA"),
    ("Serviços", r"SERVI[CÇ]O|CONTRATA|LOCA[CÇ]A?O|MANUTEN"),
]


def ipca_indice():
    url = ("https://apisidra.ibge.gov.br/values/t/1737/n1/all/v/2266/"
           "p/201901-202512/d/v2266%2013")
    dados = json.load(urllib.request.urlopen(url, timeout=120))[1:]
    return {d["D3C"]: float(d["V"]) for d in dados if d.get("V") not in (None, "...", "-")}


def carregar():
    frames = []
    for f in sorted(glob.glob(os.path.join(BASE, "Empenho_160001_*.csv"))):
        # usecols POR NOME (por índice o pandas devolve na ordem do arquivo)
        d = pd.read_csv(f, sep=";", names=COLS, encoding="utf-8", decimal=",",
                        low_memory=False, usecols=USE)[USE]
        frames.append(d)
    df = pd.concat(frames, ignore_index=True)
    df["PA"] = df["PA"].astype(str)
    df["liquido"] = (df["empenhado"].fillna(0) + df["reforco"].fillna(0)
                     - df["anulacao"].fillna(0))
    df = df[df.liquido > 0].copy()
    df["H"] = normalizar(df["historico"])

    # A data da nota vem em DOIS formatos: "DD/MM/AAAA" (2021–2025) e
    # "AAAA/MM/DD hh:mm:ss.fff" (2019–2020, arquivos que também não trazem Mes).
    # Ler só o primeiro formato deixaria 2019 e 2020 inteiros no mês de fallback.
    txt = df["dataNE"].astype(str).str.strip()
    dt = pd.to_datetime(txt, format="%d/%m/%Y", errors="coerce")
    df["data"] = dt.fillna(pd.to_datetime(txt.str[:10], format="%Y/%m/%d", errors="coerce"))
    df["comp"], falta = competencia(df)     # regra única, em regra_pei.py
    print(f"notas sem data reconhecida (caem no campo Mes ou em junho): {falta:,}")
    ipca = ipca_indice()
    df["fator"] = df["comp"].map(ipca).rdiv(ipca["202512"])
    df = df[df.fator.notna()].copy()
    df["exercicio"] = df["Ano"].astype(int)
    return df


def origem(codigo):
    c = str(codigo).strip()
    if c in FEDERAL:
        return "Federal"
    if c in ESTADUAL:
        return "Estadual"
    return "Sem detalhamento"


def marcadores(h):
    achados = [(nome, tipo) for nome, padrao, tipo in MARCADORES if re.search(padrao, h)]
    return achados


def programa_nomeado(nomes):
    # Mesmo critério da Tabela 7 do Cap. 6: só o nome próprio identifica o
    # programa. O termo genérico "educação integral" designa a política, não o
    # programa de 2023, e aparece desde 2019.
    nt = any(n in ("NOVO TEMPO", "PENT") for n in nomes)
    pei = any(n in ("PEI", "GIEI") for n in nomes)
    if nt and pei:
        return "Ambos"
    if nt:
        return "Escola do Novo Tempo"
    if pei:
        return "Educação Integral"
    return "Nenhum"


def natureza(h):
    for nome, padrao in NATUREZA:
        if re.search(padrao, h):
            return nome
    return "Outro/não identificado"


def confiabilidade(row, nomes, tipos):
    """Grau de confiabilidade do contexto, por regra explícita (aba Critérios)."""
    pa_prog = row.PA in PA_NUCLEO
    proprio = "nome próprio" in tipos
    generico = "genérico" in tipos
    correlato = bool(re.search(CORRELATOS, row.H))
    if row.classe == "EXCLUÍDO":
        return "Excluído", "captado pelo dicionário ou pelo PA, mas afastado pela regra (unidade fora da rede ou aquisição para a rede geral)"
    if proprio and pa_prog:
        return "Alta", "histórico nomeia o programa e a nota está no projeto-atividade do programa"
    if proprio:
        return "Alta", "histórico nomeia o programa (nome próprio), em projeto-atividade genérico"
    if generico and pa_prog:
        return "Média", "histórico traz só termo genérico (educação/ensino/tempo integral), reforçado pelo projeto-atividade do programa"
    if generico:
        return "Média", "histórico traz só termo genérico, em projeto-atividade genérico"
    if pa_prog and correlato:
        return "Média", "captado só pelo projeto-atividade do programa; histórico tem termo correlato ao modelo pedagógico"
    if pa_prog:
        return "Baixa", "captado só pelo projeto-atividade do programa; histórico não menciona o programa"
    return "Baixa", "sem marcador identificável"


def julgamento_amostra():
    p = os.path.join(DADOS, "amostra_julgada_pei.csv")
    if not os.path.exists(p):
        return {}
    am = pd.read_csv(p, sep=";", decimal=",", encoding="utf-8-sig")
    rot = {"ESP": "Gasto específico do programa", "ESC": "Repasse ordinário à escola do programa",
           "NAO": "Não é gasto do programa", "DUV": "Duvidoso"}
    return {str(h).strip(): rot.get(j, j) for h, j in zip(am.H, am.j)}


def main():
    df = carregar()
    df["classe"] = classificar(df)
    H = df["H"]
    captado = (H.str.contains(DICIONARIO, regex=True) | df.PA.isin(PA_NUCLEO))
    excluido = captado & (H.str.contains(FORA_DA_REDE, regex=True)
                          | df["empenho"].astype(str).isin(NE_REDE_GERAL))
    df.loc[excluido, "classe"] = "EXCLUÍDO"
    df["classe"] = df["classe"].replace({"NUCLEO": "NÚCLEO"})
    sel = df[df.classe.isin(["NÚCLEO", "ESCOLA", "EXCLUÍDO"])].copy()
    sel = sel.sort_values(["exercicio", "dataNE", "empenho"])

    julg = julgamento_amostra()
    linhas = []
    for r in sel.itertuples():
        ach = marcadores(r.H)
        nomes = [a[0] for a in ach]
        tipos = [a[1] for a in ach]
        grau, motivo = confiabilidade(r, nomes, tipos)
        principal = nomes[0] if nomes else ("PA do programa" if r.PA in PA_NUCLEO else "")
        linhas.append({
            "Nota de empenho": r.empenho,
            "Exercício": r.exercicio,
            "Competência": r.comp[:4] + "-" + r.comp[4:],
            "Data da NE": (r.data.date() if pd.notna(r.data) else None),
            "Projeto-atividade (PA)": r.PA,
            "PA do programa?": "Sim" if r.PA in PA_NUCLEO else "Não",
            "Natureza da despesa (código)": r.despesa,
            "Fonte (código)": str(r.fonte).strip(),
            "Origem da fonte": origem(r.fonte),
            "Valor nominal (R$)": round(float(r.liquido), 2),
            "Fator IPCA (dez/2025)": round(float(r.fator), 6),
            "Valor real dez/2025 (R$)": None,   # fórmula
            "Classe": r.classe,
            "Palavra-chave principal": principal,
            "Todas as palavras-chave": "; ".join(nomes),
            "Programa nomeado": programa_nomeado(nomes),
            "Natureza do objeto": natureza(r.H),
            "Grau de confiabilidade": grau,
            "Justificativa do grau": motivo,
            "Julgamento na amostra de validação": julg.get(r.H.strip(), ""),
            "Histórico": str(r.historico).strip(),
        })
    tab = pd.DataFrame(linhas)
    escrever(tab, df)


def escrever(tab, df):
    wb = Workbook()
    fonte = Font(name="Arial", size=10)
    negrito = Font(name="Arial", size=10, bold=True)
    cab_fill = PatternFill("solid", fgColor="D9E1F2")
    borda = Border(bottom=Side(style="thin", color="999999"))

    # ------------------------------------------------------------ Empenhos
    ws = wb.active
    ws.title = "Empenhos"
    cols = list(tab.columns)
    ws.append(cols)
    for c in ws[1]:
        c.font = negrito
        c.fill = cab_fill
        c.alignment = Alignment(wrap_text=True, vertical="center")
        c.border = borda
    ci = {c: i + 1 for i, c in enumerate(cols)}
    L = {c: get_column_letter(i) for c, i in ci.items()}
    for i, row in enumerate(tab.itertuples(index=False), start=2):
        ws.append(list(row))
        ws.cell(i, ci["Valor real dez/2025 (R$)"]).value = (
            "=%s%d*%s%d" % (L["Valor nominal (R$)"], i, L["Fator IPCA (dez/2025)"], i))
    n = len(tab) + 1
    for row in ws.iter_rows(min_row=2, max_row=n):
        for c in row:
            c.font = fonte
    for nome in ("Valor nominal (R$)", "Valor real dez/2025 (R$)"):
        for r in range(2, n + 1):
            ws.cell(r, ci[nome]).number_format = '#,##0.00'
    for r in range(2, n + 1):
        ws.cell(r, ci["Fator IPCA (dez/2025)"]).number_format = '0.000000'
        ws.cell(r, ci["Data da NE"]).number_format = 'DD/MM/YYYY'
        ws.cell(r, ci["Histórico"]).alignment = Alignment(wrap_text=False)
    larguras = {"Nota de empenho": 15, "Exercício": 9, "Competência": 11, "Data da NE": 11,
                "Projeto-atividade (PA)": 10, "PA do programa?": 10,
                "Natureza da despesa (código)": 12, "Fonte (código)": 12, "Origem da fonte": 16,
                "Valor nominal (R$)": 16, "Fator IPCA (dez/2025)": 11,
                "Valor real dez/2025 (R$)": 18, "Classe": 11, "Palavra-chave principal": 20,
                "Todas as palavras-chave": 28, "Programa nomeado": 20, "Natureza do objeto": 24,
                "Grau de confiabilidade": 13, "Justificativa do grau": 60,
                "Julgamento na amostra de validação": 30, "Histórico": 100}
    for c, w in larguras.items():
        ws.column_dimensions[L[c]].width = w
    ws.freeze_panes = "A2"
    ws.auto_filter.ref = "A1:%s%d" % (get_column_letter(len(cols)), n)
    ws.row_dimensions[1].height = 42
    ws.cell(1, ci["Valor real dez/2025 (R$)"]).comment = Comment(
        "Fórmula: valor nominal × fator IPCA. Fator = índice de dez/2025 ÷ índice do mês da "
        "nota (IBGE/SIDRA, tabela 1737, variável 2266).", "planilha_empenhos_ei.py")
    ws.cell(1, ci["Grau de confiabilidade"]).comment = Comment(
        "Regra explícita na aba Critérios.", "planilha_empenhos_ei.py")

    # ------------------------------------------------------------ Síntese
    sn = wb.create_sheet("Síntese")
    anos = sorted(tab["Exercício"].unique())
    E = "Empenhos"
    def sumifs(crits):
        base = "SUMIFS(%s!$%s$2:$%s$%d" % (E, L["Valor real dez/2025 (R$)"],
                                          L["Valor real dez/2025 (R$)"], n)
        for col, val in crits:
            base += ",%s!$%s$2:$%s$%d,%s" % (E, L[col], L[col], n, val)
        return "=" + base + ")"

    def bloco(titulo, categoria_col, categorias, linha):
        sn.cell(linha, 1, titulo).font = negrito
        linha += 1
        sn.cell(linha, 1, categoria_col).font = negrito
        for j, a in enumerate(anos):
            c = sn.cell(linha, 2 + j, str(a)); c.font = negrito; c.fill = cab_fill
            c.alignment = Alignment(horizontal="center")
        c = sn.cell(linha, 2 + len(anos), "Total"); c.font = negrito; c.fill = cab_fill
        sn.cell(linha, 1).fill = cab_fill
        linha += 1
        ini = linha
        for cat in categorias:
            sn.cell(linha, 1, cat).font = fonte
            for j, a in enumerate(anos):
                c = sn.cell(linha, 2 + j, sumifs([("Exercício", a), (categoria_col, '"%s"' % cat)]))
                c.number_format = '#,##0'; c.font = fonte
            col_fim = get_column_letter(1 + len(anos))
            c = sn.cell(linha, 2 + len(anos), "=SUM(B%d:%s%d)" % (linha, col_fim, linha))
            c.number_format = '#,##0'; c.font = fonte
            linha += 1
        sn.cell(linha, 1, "Total").font = negrito
        for j in range(len(anos) + 1):
            col = get_column_letter(2 + j)
            c = sn.cell(linha, 2 + j, "=SUM(%s%d:%s%d)" % (col, ini, col, linha - 1))
            c.number_format = '#,##0'; c.font = negrito
        return linha + 2

    sn.cell(1, 1, "Gasto com a educação integral por exercício, em R$ de dezembro de 2025 "
                  "(soma da coluna de valor real da aba Empenhos)").font = negrito
    lin = 3
    lin = bloco("Por classe (NÚCLEO + ESCOLA = leitura ampla da Tabela 4; EXCLUÍDO não entra na série)",
                "Classe", ["NÚCLEO", "ESCOLA", "EXCLUÍDO"], lin)
    lin = bloco("Por grau de confiabilidade do contexto", "Grau de confiabilidade",
                ["Alta", "Média", "Baixa", "Excluído"], lin)
    lin = bloco("Por origem da fonte de recursos", "Origem da fonte",
                ["Federal", "Estadual", "Sem detalhamento"], lin)
    lin = bloco("Por programa nomeado no histórico", "Programa nomeado",
                ["Escola do Novo Tempo", "Educação Integral", "Ambos", "Nenhum"], lin)
    lin = bloco("Por palavra-chave principal", "Palavra-chave principal",
                [m[0] for m in MARCADORES] + ["PA do programa"], lin)
    lin = bloco("Por natureza do objeto", "Natureza do objeto",
                [nm for nm, _ in NATUREZA] + ["Outro/não identificado"], lin)
    sn.column_dimensions["A"].width = 34
    for j in range(len(anos) + 1):
        sn.column_dimensions[get_column_letter(2 + j)].width = 15

    # ------------------------------------------------------------ Critérios
    cr = wb.create_sheet("Critérios")
    texto = [
        ("O que está na aba Empenhos", ""),
        ("Universo", "Notas de empenho da UG 160001 (SEDUC/RO), exercícios 2019–2025, Portal da Transparência do Estado de Rondônia. Só notas com empenho líquido (empenhado + reforço − anulação) positivo."),
        ("Seleção", "Notas captadas pela regra única de regra_pei.py: histórico com termo do dicionário OU nota nos projetos-atividade do programa (2228 em 2019, 2371 em 2020–2023)."),
        ("Classe", "NÚCLEO = gasto que só existe porque o programa existe (gratificação, formação, material e equipamento das escolas do programa). ESCOLA = repasse ordinário (PNAE, PEALE, PROAFI, Excelência, alimentação, transporte) a unidade que é EEEMTI. EXCLUÍDO = captado, mas afastado pela regra: unidade fora da rede estadual do programa (municipal, APAE, cívico-militar) ou aquisição para a rede geral empenhada no PA do programa (8 notas revisadas uma a uma)."),
        ("Escopo", "A regra capta os DOIS programas que coexistem: Escola do Novo Tempo (LC 940/2017, Ensino Médio) e Programa de Educação Integral (LC 1.214/2023). O orçamento não os separa; a coluna 'Programa nomeado' mostra qual deles o histórico cita."),
        ("Valor", "Valor nominal = empenho líquido. Valor real = nominal × fator IPCA, com o índice do MÊS da nota (dataNE) e base dez/2025 (IBGE/SIDRA t1737 v2266). Mesma deflação da série do Bolsa Família no Cap. 6."),
        ("Nota 2019–2020", "Nos arquivos de 2019 e 2020 a data da nota vem como AAAA/MM/DD e não há campo Mes. Até 14/09/2026 os scripts da série liam só DD/MM/AAAA e deflacionavam esses dois exercícios pelo índice de junho; a leitura foi centralizada em regra_pei.competencia() e a série do Cap. 6 regerada (NÚCLEO 2019: 9,90 → 9,88 mi; 2020: 11,70 → 11,58 mi). Esta planilha e a Tabela 4 batem em todos os exercícios."),
        ("Fonte", "Código de fonte de recurso publicado pelo portal. Origem conservadora: Federal só para 118, 1569/2569 (FNDE) e 221101087/621101087 (convênios detalhados); Estadual para 100x, 112, 1500x, 2500x; o restante (221000000, 621000000, 1540001030 etc.) fica como 'Sem detalhamento', porque o código genérico não permite decidir."),
        ("Programa nomeado", "Escola do Novo Tempo = histórico com NOVO TEMPO ou PENT; Educação Integral = histórico com PEI ou GIEI (o termo genérico 'educação integral' não identifica o programa de 2023, pois aparece desde 2019). Mesmo critério da Tabela 7 do Cap. 6."),
        ("Palavra-chave", "Marcadores do dicionário encontrados no histórico normalizado (maiúsculas, sem acento). Nome próprio: NOVO TEMPO, PENT, GIEI, PEI, EEEMTI, ESCOLA DA ESCOLHA. Genérico: EDUCAÇÃO INTEGRAL, ENSINO INTEGRAL, TEMPO INTEGRAL. 'PA do programa' = a nota foi captada só pelo projeto-atividade, sem termo no histórico."),
        ("", ""),
        ("Grau de confiabilidade do contexto", ""),
        ("Alta", "O histórico nomeia o programa (nome próprio). Se, além disso, a nota está no PA do programa, a justificativa registra as duas evidências."),
        ("Média", "O histórico traz só termo genérico (educação/ensino/tempo integral); ou a nota foi captada só pelo PA do programa mas o histórico tem termo correlato ao modelo pedagógico (protagonismo, projeto de vida, tutoria, eletiva, nivelamento, estudo orientado, guias de aprendizagem, socioemocional, 'integral')."),
        ("Baixa", "A nota foi captada só pelo PA do programa e o histórico não menciona o programa nem termo correlato. É onde vive o risco de falso positivo; a validação por amostra mediu precisão de 91,9% [IC95% 86,9–96,0] para o conjunto."),
        ("Excluído", "Captado e afastado pela regra (ver Classe). Fica na planilha para auditoria e não entra na série."),
        ("Julgamento na amostra", "Para os históricos que caíram na amostra estratificada de 260 (amostra_julgada_pei.csv), a coluna traz o julgamento manual: gasto específico, repasse ordinário, não é gasto do programa, ou duvidoso. Serve de contraprova do grau atribuído por regra."),
        ("", ""),
        ("Como usar", "Filtre a aba Empenhos por Classe, Grau, Origem ou Palavra-chave; a aba Síntese soma o valor real por exercício com SUMIFS, e recalcula ao editar qualquer classe ou grau na aba Empenhos. Limite: a série mede gasto identificável, não custo total (a folha regular dos professores não é separável)."),
        ("Gerado por", "planilha_empenhos_ei.py, a partir de regra_pei.py (classificação) e serie_pei_deflacionada.py (competência e deflação)."),
    ]
    for i, (a, b) in enumerate(texto, start=1):
        ca = cr.cell(i, 1, a); ca.font = negrito if not b or a in ("Alta", "Média", "Baixa", "Excluído") else negrito
        cb = cr.cell(i, 2, b); cb.font = fonte
        cb.alignment = Alignment(wrap_text=True, vertical="top")
        ca.alignment = Alignment(vertical="top")
    cr.column_dimensions["A"].width = 30
    cr.column_dimensions["B"].width = 120

    wb.save(SAIDA)

    # conferência contra a série publicada
    print("linhas:", len(tab))
    print(tab.groupby(["Exercício", "Classe"])["Valor nominal (R$)"].sum().unstack().round(0))
    real = (tab["Valor nominal (R$)"] * tab["Fator IPCA (dez/2025)"])
    print("\nvalor real (R$ mi) por exercício e classe:")
    print((real.groupby([tab["Exercício"], tab["Classe"]]).sum().unstack() / 1e6).round(2))
    print("\ngrau de confiabilidade (nº de notas):")
    print(pd.crosstab(tab["Exercício"], tab["Grau de confiabilidade"]))
    print("\n[salvo]", SAIDA)


if __name__ == "__main__":
    main()
