# -*- coding: utf-8 -*-
"""Tabelas do PEI para o 6.2.2: origem da fonte e validacao da amostra.

Reaproveita a mesma leitura, o mesmo criterio de competencia (mes da nota) e a
mesma regra de classificacao de serie_pei_deflacionada.py, para que os numeros
batam com a Tabela 3 ja publicada no capitulo.

ORIGEM DA FONTE. O portal publica o codigo de fonte de recurso com 9 (ate 2022) ou
10 digitos (a partir de 2023). A classificacao le o mapa `Dados pesquisa/fontes_ro_mapa.csv`,
construido em 18/09/2026 a partir das normas que definem os codigos:

  2019-2022  Rondonia, Lei 4.337/2018 (LDO 2019), art. 5, par. 8 (1o digito: 1 Tesouro
             corrente, 2 outras fontes corrente, 3 Tesouro anteriores, 6 outras fontes
             anteriores) e par. 9 (especificacao: 00 ordinarios, 12 MDE, 18 FUNDEB,
             21 FNDE...). Assim 221000000 e 621000000, antes "sem detalhamento",
             sao transferencias do FNDE (federais); 118000000 e FUNDEB, nao FNDE.
  2023-2025  Brasil, STN, Portaria 710/2021 (consolidada ate a Portaria 1.701/2025),
             Anexo I (500 nao vinculados de impostos, 540 FUNDEB impostos, 569 outras
             transferencias do FNDE) e Anexo II (1o digito: 1 corrente, 2 anteriores;
             CO 1001 = MDE). Assim 1540001030 e FUNDEB, nao PDDE (que seria 551).

Tres origens: FEDERAL (FNDE), FUNDEB (reparticao intraestadual de impostos, com
complementacao da Uniao so nos codigos 541-543, ausentes na serie) e ESTADUAL
(tesouro: ordinarios e MDE). Codigo fora do mapa ABORTA a execucao, para que
nenhuma nota seja classificada em silencio. PDFs em literatura/normas-orcamentarias/.

IPCA: a API do SIDRA e' tentada primeiro; se falhar (HTTP 403 em 18/09/2026), usa o
cache local `Dados pesquisa/ipca_indice_dez2025.csv` (indice dez/2025 = 100), e o
cache e' regravado sempre que a API responder.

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

MAPA_FONTES = os.path.join(DADOS, "fontes_ro_mapa.csv")
ORIGENS = ("Federal", "FUNDEB", "Estadual")
_MAPA = None


def mapa_fontes():
    global _MAPA
    if _MAPA is None:
        m = pd.read_csv(MAPA_FONTES, sep=";", dtype=str, encoding="utf-8")
        _MAPA = dict(zip(m["codigo_portal"].str.strip(), m["origem"].str.strip()))
    return _MAPA


def origem(codigo):
    return mapa_fontes().get(str(codigo).strip())


def classificar_origem(serie):
    """Aplica o mapa e aborta se houver codigo desconhecido (nada e' classificado em silencio)."""
    o = serie.astype(str).str.strip().map(mapa_fontes())
    faltam = sorted(serie[o.isna()].astype(str).str.strip().unique())
    if faltam:
        raise SystemExit("Codigos de fonte fora de Dados pesquisa/fontes_ro_mapa.csv: "
                         + ", ".join(faltam) + " -- acrescentar ao mapa com a norma que os define.")
    return o


IPCA_CACHE = os.path.join(DADOS, "ipca_indice_dez2025.csv")


def ipca_indice():
    url = ("https://apisidra.ibge.gov.br/values/t/1737/n1/all/v/2266/"
           "p/201901-202512/d/v2266%2013")
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        dados = json.load(urllib.request.urlopen(req, timeout=120))[1:]
        ipca = {d["D3C"]: float(d["V"]) for d in dados if d.get("V") not in (None, "...", "-")}
        pd.DataFrame({"comp": list(ipca), "indice": list(ipca.values())}).to_csv(
            IPCA_CACHE, sep=";", index=False, float_format="%.9f")
        return ipca
    except Exception as e:  # SIDRA devolveu HTTP 403 em 18/09/2026
        print(f"[aviso] SIDRA indisponivel ({e}); usando o cache {os.path.basename(IPCA_CACHE)}")
        c = pd.read_csv(IPCA_CACHE, sep=";", dtype={"comp": str})
        return dict(zip(c["comp"], c["indice"].astype(float)))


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

    # competencia: mes da nota, nos dois formatos de data do portal (regra unica
    # em regra_pei.py; corrigido em 14/09/2026, 2019 e 2020 caiam em junho)
    from regra_pei import competencia
    df["comp"], _ = competencia(df)
    ipca = ipca_indice()
    base = ipca["202512"]
    df["fator"] = df["comp"].map(ipca).rdiv(base)
    sem = df[df.fator.isna()]
    if len(sem):
        print(f"[aviso] {len(sem)} notas sem IPCA para a competencia (descartadas): "
              + ", ".join(sorted(sem.comp.astype(str).unique())[:12]))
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
    nucleo["origem"] = classificar_origem(nucleo["fonte"])

    t = nucleo.pivot_table(index="exercicio", columns="origem", values="real",
                           aggfunc="sum", fill_value=0)
    for col in ORIGENS:
        if col not in t:
            t[col] = 0.0
    t = t[list(ORIGENS)]
    t["Total"] = t.sum(axis=1)
    pct = t[list(ORIGENS)].div(t["Total"], axis=0) * 100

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
