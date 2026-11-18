# -*- coding: utf-8 -*-
"""Matrículas das 20 escolas da rede estadual de educação integral (lista da
GEI/SEDUC, resposta de 11/09/2026) nos microdados do Censo Escolar, 2019-2025.

Para cada ano e escola: matrícula total, matrícula em tempo integral, e as
mesmas grandezas nos Anos Finais e no Ensino Médio. Serve ao gasto por
estudante da seção 6.2.3 (item E24 da banca).

Uso (Python portátil, modo isolado):
    python -I matriculas_escolas_programa_censo.py <pasta_dos_zips>
A pasta deve ter m2019.zip ... m2025.zip, baixados de
https://download.inep.gov.br/dados_abertos/microdados_censo_escolar_<ano>.zip
(2025: ..._2025_.zip). Saída: Dados pesquisa/matriculas_escolas_programa_2019_2025.csv
"""
import os, sys, zipfile
import pandas as pd

sys.stdout.reconfigure(encoding="utf-8")
RAIZ = os.path.dirname(os.path.abspath(__file__))
PASTA = sys.argv[1]

# INEP -> (escola, vínculo em 2026), da resposta da GEI
ESCOLAS = {
    11026545: ("EEEF Honorina Lucas de Brito", "PEI"),
    11029161: ("EEEF Monteiro Lobato", "PEI"),
    11022230: ("EEEFM Alexandre de Gusmão", "PEI"),
    11037334: ("EEEFM Prof. Valdir Monfredinho", "PEI"),
    11000597: ("EEEFM Bela Vista", "PEI"),
    11001364: ("EEEFM Juscelino Kubitschek de Oliveira", "PEI"),
    11033428: ("EEEFM Dep. Genival Nunes da Costa", "PEI"),
    # a lista da GEI traz 11024969; o código no Censo é 11024968 (conferido pelo nome e município)
    11024968: ("EEEMTI Juscelino Kubitschek de Oliveira", "PEI e PENT"),
    11039582: ("EEEMTI Marechal Rondon", "PEI e PENT"),
    11011491: ("EEEMTI Capitão Sílvio de Farias", "PEI e PENT"),
    11047208: ("EEEMTI Jovem Gonçalves Vilela", "PEI e PENT"),
    11027347: ("EEEMTI Clodoaldo Nunes de Almeida", "PEI e PENT"),
    11049634: ("EEEMTI Alejandro Yague Mayor", "PENT"),
    11000678: ("EEEMTI Brasília", "PENT"),
    11029439: ("EEEMTI Cândido Portinari", "PENT"),
    11007885: ("EEEMTI Heitor Villa-Lobos", "PENT"),
    11046740: ("EEEMTI Josino Brito", "PENT"),
    11006641: ("EEEMTI Simon Bolívar", "PENT"),
    11028424: ("EEEMTI 7 de Setembro", "PENT"),
    11049936: ("EEEMTI Lydia Johnson de Macedo", "PENT"),
}
COLS = ["QT_MAT_BAS", "QT_MAT_BAS_INT", "QT_MAT_FUND_AF", "QT_MAT_FUND_AF_INT",
        "QT_MAT_MED", "QT_MAT_MED_INT"]


def arquivo_escolas(z):
    nomes = [n for n in z.namelist() if n.lower().endswith(".csv")]
    for termo in ("microdados_ed_basica", "tabela_matricula"):
        for n in nomes:
            if termo in n.lower():
                return n
    raise FileNotFoundError(nomes)


linhas = []
for ano in range(2019, 2026):
    with zipfile.ZipFile(os.path.join(PASTA, f"m{ano}.zip")) as z:
        nome = arquivo_escolas(z)
        with z.open(nome) as f:
            cab = pd.read_csv(f, sep=";", encoding="latin-1", nrows=0).columns
        faltam = [c for c in COLS + ["CO_ENTIDADE"] if c not in cab]
        if faltam:
            print(ano, "colunas ausentes:", faltam)
        usar = [c for c in ["CO_ENTIDADE"] + COLS if c in cab]
        with z.open(nome) as f:
            for parte in pd.read_csv(f, sep=";", encoding="latin-1", usecols=usar,
                                     chunksize=100_000, low_memory=False):
                sel = parte[parte["CO_ENTIDADE"].isin(ESCOLAS)]
                for _, r in sel.iterrows():
                    d = {"ano": ano, "co_entidade": int(r["CO_ENTIDADE"])}
                    d.update({c: r.get(c) for c in COLS})
                    linhas.append(d)

df = pd.DataFrame(linhas)
df["escola"] = df.co_entidade.map(lambda c: ESCOLAS[c][0])
df["vinculo_2026"] = df.co_entidade.map(lambda c: ESCOLAS[c][1])
saida = os.path.join(RAIZ, "Dados pesquisa", "matriculas_escolas_programa_2019_2025.csv")
df.to_csv(saida, sep=";", decimal=",", index=False)
print("[tabela]", saida)

ausentes = {a: sorted(set(ESCOLAS) - set(df[df.ano == a].co_entidade)) for a in range(2019, 2026)}
print("escolas ausentes por ano:", {a: len(v) for a, v in ausentes.items()})
tot = df.groupby("ano")[COLS].sum()
tot["escolas"] = df.groupby("ano").co_entidade.nunique()
tot["escolas_com_integral"] = df[df.QT_MAT_BAS_INT.fillna(0) > 0].groupby("ano").co_entidade.nunique()
print(tot.to_string())
print(df.pivot_table(index="escola", columns="ano", values="QT_MAT_BAS_INT", aggfunc="sum").to_string())
