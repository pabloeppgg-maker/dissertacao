# -*- coding: utf-8 -*-
"""Tabela municipal da transferência de renda contra a pobreza registrada (E23).

Responde ao item E23 da banca de qualificação (23/09/2026): incluir, por
município, população, famílias no Cadastro Único, famílias beneficiárias,
cobertura, valor transferido e indicadores de pobreza.

Não coleta nada novo: cruza bases já produzidas pelo projeto.
- População: Censo Demográfico 2022 (base_analise_ro_2025.csv, populacao_ibge_ro.py).
- Cadastro Único, dez/2025: famílias cadastradas e em pobreza, inclusive extrema
  pobreza (cadunico_pobreza_ro.csv, cadunico_pobreza_ro.py).
- Transferência de renda, 2025: famílias atendidas (média mensal) e valor real em
  R$ de dez/2025 (bf_tabela_municipios.csv, serie_bf_deflacionada.py).
- Tempo integral: % das matrículas da educação básica e do ensino médio em
  jornada integral, Censo Escolar 2025 (base_analise_ro_2025.csv).

Saídas em Dados pesquisa/:
- bf_pobreza_municipios_2025.csv  (uma linha por município; Apêndice B)
- bf_pobreza_quartis_2025.csv     (quatro grupos de 13 municípios; tabela de 6.2.1)
e as duas tabelas em Markdown na tela, prontas para colar.

Grupos: quartis da pobreza registrada por mil habitantes. Indicadores dos grupos
são razões de somas (ponderadas pela população), não médias das razões.

Uso:  python tabela_municipal_bf_pobreza.py
"""
import os

import pandas as pd

PROJ = os.path.dirname(os.path.abspath(__file__))
DADOS = os.path.join(PROJ, "Dados pesquisa")


def br(x, casas=0):
    s = f"{x:,.{casas}f}"
    return s.replace(",", "X").replace(".", ",").replace("X", ".")


def carregar():
    base = pd.read_csv(os.path.join(DADOS, "base_analise_ro_2025.csv"), sep=";",
                       encoding="utf-8-sig")
    base["cod6"] = base.COD_IBGE_MUN // 10
    cad = pd.read_csv(os.path.join(DADOS, "cadunico_pobreza_ro.csv"), sep=";")
    cad = cad[cad.ano == 2025].rename(columns={"cod_ibge6": "cod6"})
    bf = pd.read_csv(os.path.join(DADOS, "bf_tabela_municipios.csv"), sep=";",
                     decimal=",")
    bf = bf[bf.ano == 2025].rename(columns={"cod_ibge": "cod6"})

    df = (base[["cod6", "NO_MUNICIPIO", "POP_2022", "QT_MAT_BAS", "QT_MAT_BAS_INT",
                "QT_MAT_MED", "QT_MAT_MED_INT"]]
          .merge(cad[["cod6", "fam_cadastradas", "fam_extrema_pobreza", "fam_pobreza"]],
                 on="cod6", validate="1:1")
          .merge(bf[["cod6", "familias_media_mes", "valor_real"]], on="cod6",
                 validate="1:1"))
    if len(df) != 52:
        raise SystemExit("esperados 52 municípios, vieram %d" % len(df))
    df["fam_pob"] = df.fam_extrema_pobreza + df.fam_pobreza
    return df


def indicadores(g):
    """Indicadores como razão de somas."""
    pop = g.POP_2022.sum()
    return {
        "pop": pop,
        "cad_1000": 1000 * g.fam_cadastradas.sum() / pop,
        "pob_1000": 1000 * g.fam_pob.sum() / pop,
        "ext_pob": 100 * g.fam_extrema_pobreza.sum() / g.fam_pob.sum(),
        "benef_1000": 1000 * g.familias_media_mes.sum() / pop,
        "cobertura": 100 * g.familias_media_mes.sum() / g.fam_pob.sum(),
        "valor_hab": g.valor_real.sum() / pop,
        "valor_mi": g.valor_real.sum() / 1e6,
        "part_valor": None,
        "int_bas": 100 * g.QT_MAT_BAS_INT.sum() / g.QT_MAT_BAS.sum(),
        "int_med": 100 * g.QT_MAT_MED_INT.sum() / g.QT_MAT_MED.sum(),
    }


def main():
    df = load = carregar()
    df["pob_1000"] = 1000 * df.fam_pob / df.POP_2022
    df["cad_1000"] = 1000 * df.fam_cadastradas / df.POP_2022
    df["benef_1000"] = 1000 * df.familias_media_mes / df.POP_2022
    df["cobertura"] = 100 * df.familias_media_mes / df.fam_pob
    df["valor_hab"] = df.valor_real / df.POP_2022
    df["int_bas"] = 100 * df.QT_MAT_BAS_INT / df.QT_MAT_BAS
    df = df.sort_values("pob_1000", ascending=False).reset_index(drop=True)

    # quartis: 13 municípios cada, do mais pobre ao menos pobre
    df["grupo"] = [i // 13 + 1 for i in range(52)]
    total_valor = df.valor_real.sum()

    linhas = []
    for gq, g in df.groupby("grupo"):
        d = indicadores(g)
        d.update(grupo=gq, n=len(g), faixa_min=g.pob_1000.min(),
                 faixa_max=g.pob_1000.max(),
                 part_valor=100 * g.valor_real.sum() / total_valor,
                 tem_pvh="Porto Velho" in set(g.NO_MUNICIPIO))
        linhas.append(d)
    d = indicadores(df)
    d.update(grupo="Rondônia", n=52, faixa_min=df.pob_1000.min(),
             faixa_max=df.pob_1000.max(), part_valor=100.0, tem_pvh=True)
    linhas.append(d)
    q = pd.DataFrame(linhas)

    df.to_csv(os.path.join(DADOS, "bf_pobreza_municipios_2025.csv"), sep=";",
              decimal=",", index=False, encoding="utf-8-sig")
    q.to_csv(os.path.join(DADOS, "bf_pobreza_quartis_2025.csv"), sep=";",
             decimal=",", index=False, encoding="utf-8-sig")

    nomes = {1: "1º quartil (maior pobreza)", 2: "2º quartil", 3: "3º quartil",
             4: "4º quartil (menor pobreza)", "Rondônia": "Rondônia"}
    print("| Grupo de municípios | Pobreza por mil hab. (faixa) | População | "
          "Cadastradas por mil hab. | Em pobreza por mil hab. | Extrema pobreza (% dos pobres) | "
          "Beneficiárias por mil hab. | Beneficiárias / em pobreza | "
          "Valor real por habitante | Matrículas em tempo integral |")
    print("|---|---|---|---|---|---|---|---|---|---|")
    for _, r in q.iterrows():
        print(f"| {nomes[r.grupo]} | {br(r.faixa_min, 1)} a {br(r.faixa_max, 1)} | "
              f"{br(r['pop'])} | {br(r.cad_1000, 1)} | {br(r.pob_1000, 1)} | "
              f"{br(r.ext_pob, 1)}% | {br(r.benef_1000, 1)} | {br(r.cobertura, 1)}% | "
              f"R$ {br(r.valor_hab)} | {br(r.int_bas, 1)}% |")
    print()
    for _, r in q.iterrows():
        print(nomes[r.grupo], "valor R$ mi", br(r.valor_mi, 1), "part.", br(r.part_valor, 1),
              "int_med", br(r.int_med, 1), "PVH" if r.tem_pvh else "")
    print()
    print("| Município | População em 2022 | Famílias no CadÚnico | Famílias em pobreza | "
          "Pobreza por mil hab. | Famílias atendidas (média 2025) | Atendidas / em pobreza (%) | "
          "R$ mil 2025 | R$ por hab. |")
    print("|---|---|---|---|---|---|---|---|---|")
    for _, r in df.iterrows():
        print(f"| {r.NO_MUNICIPIO} | {br(r.POP_2022)} | {br(r.fam_cadastradas)} | "
              f"{br(r.fam_pob)} | {br(r.pob_1000, 1)} | {br(r.familias_media_mes)} | "
              f"{br(r.cobertura, 1)} | {br(r.valor_real / 1000)} | {br(r.valor_hab)} |")
    print()
    print("Total pop", br(df.POP_2022.sum()), "cad", br(df.fam_cadastradas.sum()),
          "pob", br(df.fam_pob.sum()), "benef", br(df.familias_media_mes.sum()),
          "valor mil", br(df.valor_real.sum() / 1000))
    print("cobertura min/max:", df.loc[df.cobertura.idxmin(), "NO_MUNICIPIO"],
          br(df.cobertura.min(), 1), "/", df.loc[df.cobertura.idxmax(), "NO_MUNICIPIO"],
          br(df.cobertura.max(), 1))
    print("cobertura <100%:", (df.cobertura < 100).sum(), "municípios")


if __name__ == "__main__":
    main()
