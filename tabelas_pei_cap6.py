# -*- coding: utf-8 -*-
"""Tabelas do PEI para o 6.2.2: origem da fonte e validacao da amostra.

Reaproveita a mesma leitura, o mesmo criterio de competencia (mes da nota) e a
mesma regra de classificacao de serie_pei_deflacionada.py, para que os numeros
batam com a Tabela 3 ja publicada no capitulo.

ORIGEM DA FONTE. O portal publica o codigo de fonte de recurso. A classificacao
aqui e' deliberadamente conservadora e so' chama de FEDERAL o que o codigo
identifica sem ambiguidade:

  FEDERAL      118 e 1569/2569 (transferencias do FNDE) e 221101087/621101087
               (convenios com detalhamento informado)
  ESTADUAL     100x, 112, 1500x, 2500x (tesouro estadual e recursos de impostos)
  SEM DETALHE  221000000, 621000000, 1540001030 e afins: o codigo generico nao
               informa a especificacao, de modo que a origem nao e' decidivel
               pelo dado publicado

A terceira classe existe porque omitir o dado indeterminado e' pior do que
exibi-lo: em 2021 e 2022 ela responde por quase todo o gasto, e e' isso que
impede afirmar que houve retirada federal justamente naqueles anos.

Uso:  python tabelas_pei_cap6.py
"""
import glob
import json
import os
import sys
import unicodedata
import urllib.request

import pandas as pd

PROJ = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, PROJ)
DADOS = os.path.join(PROJ, "Dados pesquisa")
BASE = os.path.join(DADOS, "dados_empenho_seduc")

COLS = ["unidadeGestora", "unidade", "despesa", "empenho", "dataNE", "modEmpenho", "fu", "sfu",
        "prog", "PA", "noMes", "ateoMes", "tipAdmin", "tipodePoder01", "empenhado", "reforco",
        "anulacao", "saldoEmpenho", "empenhosaLiquidar", "liquidadosaPagar",
        "pagamentosdoExercicio", "emLiquidacao", "totalaPagar", "liquidadonoExercicio",
        "Ano", "anoId", "fonte", "Mes", "AteMes", "historico"]
USE = ["PA", "empenho", "dataNE", "empenhado", "reforco", "anulacao", "Ano", "Mes",
       "fonte", "historico"]

FEDERAL = {"118000000", "1569000001", "2569000001", "221101087", "621101087"}
ESTADUAL = {"100001005", "100001020", "100001024", "112000000",
            "1500000001", "1500001001", "2500001001"}


def origem(codigo):
    c = str(codigo).strip()
    if c in FEDERAL:
        return "Federal"
    if c in ESTADUAL:
        return "Estadual"
    return "Sem detalhamento"


def ipca_indice():
    url = ("https://apisidra.ibge.gov.br/values/t/1737/n1/all/v/2266/"
           "p/201901-202512/d/v2266%2013")
    dados = json.load(urllib.request.urlopen(url, timeout=120))[1:]
    return {d["D3C"]: float(d["V"]) for d in dados if d.get("V") not in (None, "...", "-")}


def carregar():
    frames = []
    for f in sorted(glob.glob(os.path.join(BASE, "Empenho_160001_*.csv"))):
        # usecols POR NOME: por indice o pandas devolve na ordem do arquivo e a
        # renomeacao trocaria os campos de lugar (mesma armadilha do script da serie)
        d = pd.read_csv(f, sep=";", names=COLS, encoding="utf-8", decimal=",",
                        low_memory=False, usecols=USE)[USE]
        frames.append(d)
    df = pd.concat(frames, ignore_index=True)
    df["PA"] = df["PA"].astype(str)
    df["liquido"] = (df["empenhado"].fillna(0) + df["reforco"].fillna(0)
                     - df["anulacao"].fillna(0))
    df = df[df.liquido > 0].copy()
    df["H"] = df["historico"].fillna("").map(
        lambda s: "".join(c for c in unicodedata.normalize("NFKD", str(s))
                          if not unicodedata.combining(c)).upper())

    # competencia: mes da nota; se ausente, cai para o campo Mes (igual a' serie)
    dt = pd.to_datetime(df["dataNE"], format="%d/%m/%Y", errors="coerce")
    comp = dt.dt.strftime("%Y%m")
    falta = comp.isna()
    df["comp"] = comp.where(~falta,
                            df["Ano"].astype(str) + df["Mes"].fillna(6).astype(int).map("{:02d}".format))
    ipca = ipca_indice()
    base = ipca["202512"]
    df["fator"] = df["comp"].map(ipca).rdiv(base)
    df = df[df.fator.notna()].copy()
    df["real"] = df.liquido * df.fator
    # o ano da tabela e' o EXERCICIO (campo Ano), como na serie ja publicada; a
    # competencia entra so' na deflacao. Agrupar pela competencia daria totais
    # diferentes em 2019 e 2020, onde ha notas com dataNE de outro exercicio.
    df["exercicio"] = df["Ano"].astype(int)

    from regra_pei import classificar
    df["classe"] = classificar(df)
    return df


def main():
    df = carregar()
    nucleo = df[df.classe == "NUCLEO"].copy()
    nucleo["origem"] = nucleo["fonte"].map(origem)

    t = nucleo.pivot_table(index="exercicio", columns="origem", values="real",
                           aggfunc="sum", fill_value=0)
    for col in ("Federal", "Estadual", "Sem detalhamento"):
        if col not in t:
            t[col] = 0.0
    t = t[["Federal", "Estadual", "Sem detalhamento"]]
    t["Total"] = t.sum(axis=1)
    pct = t[["Federal", "Estadual", "Sem detalhamento"]].div(t["Total"], axis=0) * 100

    print("=" * 92)
    print("ORIGEM DO GASTO PROPRIO DO PEI (NUCLEO), em R$ de dezembro de 2025")
    print("=" * 92)
    print(t.apply(lambda c: c.map("{:,.0f}".format)).to_string())
    print("\nem % do total do ano:")
    print(pct.round(1).to_string())

    t.join(pct, rsuffix="_pct").to_csv(
        os.path.join(DADOS, "pei_tabela_origem_fonte.csv"), sep=";", decimal=",",
        float_format="%.6f", encoding="utf-8")

    # -------------------------------------------------------------- amostra
    am = pd.read_csv(os.path.join(DADOS, "amostra_julgada_pei.csv"), sep=";", decimal=",")
    am.columns = [c.strip().lstrip("﻿") for c in am.columns]
    v = (am.groupby("estrato")
           .agg(n=("id", "size"), N=("N_estrato", "first"), V=("V_estrato", "first")))
    julg = pd.crosstab(am.estrato, am.j)
    v = v.join(julg)
    print("\n" + "=" * 92)
    print("AMOSTRA DE VALIDACAO POR ESTRATO (260 historicos distintos)")
    print("=" * 92)
    print(v.to_string())
    v.to_csv(os.path.join(DADOS, "pei_tabela_validacao_amostra.csv"), sep=";",
             decimal=",", encoding="utf-8")
    print("\n[salvo] pei_tabela_origem_fonte.csv e pei_tabela_validacao_amostra.csv")


if __name__ == "__main__":
    main()
