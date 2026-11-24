# -*- coding: utf-8 -*-
"""Rendimento escolar (aprovação, reprovação e abandono) das escolas da rede
estadual de educação integral, 2019-2025, comparado com as demais escolas
estaduais de Rondônia. Responde aos itens E27 (acesso, permanência, trajetória)
e E28 (cautela com os indicadores) da banca de qualificação.

Fontes (INEP, dados públicos):
- Taxas de Rendimento Escolar por escola, <ano>:
  https://download.inep.gov.br/informacoes_estatisticas/indicadores_educacionais/<ano>/tx_rend_escolas_<ano>.zip
  (pasta com tx_rend_escolas_<ano>.xlsx, já extraídos)
- Microdados do Censo Escolar (m<ano>.zip), para o peso de cada escola: as
  matrículas dos Anos Finais e do Ensino Médio.

As taxas do INEP são por escola. Os agregados por grupo são médias ponderadas
pela matrícula da etapa no Censo; escolas sem taxa na etapa ("--") ficam fora.
É uma aproximação: o INEP calcula as taxas sobre a matrícula com situação de
rendimento, não sobre a matrícula inicial.

Uso (Python portátil, modo isolado):
    python -I rendimento_escolas_programa.py <pasta_xlsx_rendimento> <pasta_zips_censo>
Saídas em Dados pesquisa/:
    rendimento_escolas_estaduais_ro_2019_2025.csv  (escola x ano)
    rendimento_programa_x_rede_2019_2025.csv       (grupo x etapa x ano)
"""
import os
import sys
import zipfile

import openpyxl
import pandas as pd

sys.stdout.reconfigure(encoding="utf-8")
RAIZ = os.path.dirname(os.path.abspath(__file__))
PASTA_REND, PASTA_CENSO = sys.argv[1], sys.argv[2]
DADOS = os.path.join(RAIZ, "Dados pesquisa")
ANOS = range(2019, 2026)

# as 20 escolas da rede (lista da GEI/SEDUC, 11/09/2026), como em matriculas_escolas_programa_censo.py
PROGRAMA = {11026545, 11029161, 11022230, 11037334, 11000597, 11001364, 11033428,
            11024968, 11039582, 11011491, 11047208, 11027347, 11049634, 11000678,
            11029439, 11007885, 11046740, 11006641, 11028424, 11049936}
TAXAS = {"1": "aprovacao", "2": "reprovacao", "3": "abandono"}
ETAPAS = {"FUN_AF": "Anos Finais", "MED": "Ensino Médio"}
ANTIGO = {"Ano": "NU_ANO_CENSO", "TIPOLOCA": "NO_CATEGORIA", "Dependad": "NO_DEPENDENCIA"}
for _pref, _t in (("tap", "1"), ("tre", "2"), ("tab", "3")):
    # o código F04 está na coluna rotulada "Anos Finais" (mesma posição de 1_CAT_FUN_AF);
    # F58 é a do 1º ano: os códigos antigos do INEP não correspondem aos rótulos
    ANTIGO[f"{_pref}_F04"] = f"{_t}_CAT_FUN_AF"
    ANTIGO[f"{_pref}_MED"] = f"{_t}_CAT_MED"


def ler_rendimento(ano):
    caminho = os.path.join(PASTA_REND, f"tx_rend_escolas_{ano}.xlsx")
    ws = openpyxl.load_workbook(caminho, read_only=True).worksheets[0]
    cab, linhas = None, []
    for r in ws.iter_rows(values_only=True):
        if cab is None:
            if r and r[0] in ("NU_ANO_CENSO", "Ano") and "CO_ENTIDADE" in r:
                # 2019-2020 usam tap/tre/tab; 2021 em diante, 1/2/3_CAT
                cab = [ANTIGO.get(str(c).strip(), str(c).strip()) if c is not None else "" for c in r]
                idx = {c: i for i, c in enumerate(cab)}
                quero = ["CO_ENTIDADE", "NO_ENTIDADE", "NO_MUNICIPIO", "NO_CATEGORIA"] + \
                        [f"{t}_CAT_{e}" for t in TAXAS for e in ETAPAS]
                faltam = [q for q in quero if q not in idx]
                if faltam:
                    raise SystemExit(f"{ano}: colunas ausentes {faltam}")
            continue
        if r[idx["SG_UF"]] != "RO" or r[idx["NO_DEPENDENCIA"]] != "Estadual":
            continue
        linhas.append({q: r[idx[q]] for q in quero})
    df = pd.DataFrame(linhas)
    for c in df.columns:
        if "_CAT_" in c:
            df[c] = pd.to_numeric(df[c], errors="coerce")
    df["ano"] = ano
    df["CO_ENTIDADE"] = df.CO_ENTIDADE.astype(int)
    return df


def ler_matriculas(ano):
    with zipfile.ZipFile(os.path.join(PASTA_CENSO, f"m{ano}.zip")) as z:
        nome = next(n for n in z.namelist() if n.lower().endswith(".csv")
                    and ("microdados_ed_basica" in n.lower() or "tabela_matricula" in n.lower()))
        usar = ["CO_ENTIDADE", "CO_UF", "TP_DEPENDENCIA", "QT_MAT_FUND_AF", "QT_MAT_MED"]
        partes = []
        with z.open(nome) as f:
            for p in pd.read_csv(f, sep=";", encoding="latin-1", usecols=usar,
                                 chunksize=100_000, low_memory=False):
                partes.append(p[(p.CO_UF == 11) & (p.TP_DEPENDENCIA == 2)])
    m = pd.concat(partes)
    m["ano"] = ano
    return m[["ano", "CO_ENTIDADE", "QT_MAT_FUND_AF", "QT_MAT_MED"]]


def main():
    rend = pd.concat([ler_rendimento(a) for a in ANOS])
    mat = pd.concat([ler_matriculas(a) for a in ANOS])
    df = rend.merge(mat, on=["ano", "CO_ENTIDADE"], how="left", validate="1:1")
    df["grupo"] = df.CO_ENTIDADE.map(lambda c: "Programa" if c in PROGRAMA else "Demais estaduais")
    df.to_csv(os.path.join(DADOS, "rendimento_escolas_estaduais_ro_2019_2025.csv"),
              sep=";", decimal=",", index=False, encoding="utf-8-sig")

    achadas = df[df.grupo == "Programa"].groupby("ano").CO_ENTIDADE.nunique()
    print("escolas do programa com linha no INEP:", achadas.to_dict())
    print("sem matrícula no Censo (peso ausente):", int(df.QT_MAT_MED.isna().sum()))

    out = []
    for (ano, grupo), g in df.groupby(["ano", "grupo"]):
        for e, rotulo in ETAPAS.items():
            peso = g["QT_MAT_FUND_AF" if e == "FUN_AF" else "QT_MAT_MED"].fillna(0)
            d = {"ano": ano, "grupo": grupo, "etapa": rotulo}
            ok = g[f"1_CAT_{e}"].notna() & (peso > 0)
            d["escolas"] = int(ok.sum())
            d["matriculas"] = int(peso[ok].sum())
            for t, nome in TAXAS.items():
                v = g.loc[ok, f"{t}_CAT_{e}"]
                d[nome] = (v * peso[ok]).sum() / peso[ok].sum() if ok.any() else None
            out.append(d)
    res = pd.DataFrame(out)
    res.to_csv(os.path.join(DADOS, "rendimento_programa_x_rede_2019_2025.csv"),
               sep=";", decimal=",", index=False, encoding="utf-8-sig")
    pd.set_option("display.width", 200)
    for etapa in ETAPAS.values():
        print("\n==", etapa)
        print(res[res.etapa == etapa].pivot_table(index="ano", columns="grupo",
              values=["escolas", "matriculas", "aprovacao", "reprovacao", "abandono"]).round(1).to_string())
    prog = df[df.grupo == "Programa"]
    print("\n== abandono no Ensino Médio, escolas do programa")
    print(prog.pivot_table(index="NO_ENTIDADE", columns="ano", values="3_CAT_MED").round(1).to_string())


if __name__ == "__main__":
    main()
