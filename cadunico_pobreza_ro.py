# -*- coding: utf-8 -*-
"""Coleta a pobreza registrada no Cadastro Único nos 52 municípios de Rondônia.

Responde ao item C1 da banca de qualificação (23/09/2026): uma variável de
pobreza por município para medir as duas políticas contra a mesma base de
carência.

Fonte: API pública MI Social da SAGI/MDS (a mesma base do painel VIS Data 3),
competência de dezembro de cada ano, 2019 a 2025. A faixa de renda familiar per
capita até meio salário mínimo se decompõe em três grupos que somam o total:
extrema pobreza + pobreza + baixa renda = cadastradas com renda até 1/2 SM.

Ressalvas que acompanham o dado no texto:
- é pobreza REGISTRADA (renda declarada pela família e captada pelo cadastro),
  não a pobreza da população;
- as linhas de extrema pobreza e de pobreza mudaram no período; a classificação
  de cada competência segue a linha vigente naquela data.

Saída: Dados pesquisa/cadunico_pobreza_ro.csv (uma linha por município e ano).

Uso:  python cadunico_pobreza_ro.py
"""
import json
import os
import urllib.request

import pandas as pd

PROJ = os.path.dirname(os.path.abspath(__file__))
SAIDA = os.path.join(PROJ, "Dados pesquisa", "cadunico_pobreza_ro.csv")
API = "https://aplicacoes.mds.gov.br/sagi/servicos/misocial"

CAMPOS = {
    "codigo_ibge": "cod_ibge6",
    "anomes_s": "anomes",
    "cadun_qtde_fam_sit_extrema_pobreza_s": "fam_extrema_pobreza",
    "cadun_qtde_fam_sit_pobreza_s": "fam_pobreza",
    "cadun_qtd_familias_cadastradas_baixa_renda_i": "fam_baixa_renda",
    "cadun_qtd_familias_cadastradas_rfpc_ate_meio_sm_i": "fam_ate_meio_sm",
    "cadun_qtd_familias_cadastradas_i": "fam_cadastradas",
}


def baixar(ano):
    params = ("q=*:*&fq=codigo_ibge:11*&fq=anomes_s:%d12&wt=json&rows=100&fl=%s"
              % (ano, ",".join(CAMPOS)))
    with urllib.request.urlopen("%s?%s" % (API, params), timeout=120) as r:
        docs = json.load(r)["response"]["docs"]
    if len(docs) != 52:
        raise SystemExit("dez/%d: esperados 52 municípios, vieram %d" % (ano, len(docs)))
    return docs


def main():
    linhas = []
    for ano in range(2019, 2026):
        for d in baixar(ano):
            linhas.append({novo: d.get(velho) for velho, novo in CAMPOS.items()})
        print("dez/%d ok" % ano)
    df = pd.DataFrame(linhas)
    for c in CAMPOS.values():
        if c.startswith("fam_"):
            df[c] = pd.to_numeric(df[c]).astype(int)
    df["ano"] = df["anomes"].astype(str).str[:4].astype(int)
    df["cod_ibge6"] = df["cod_ibge6"].astype(int)

    # A decomposição tem de fechar: extrema + pobreza + baixa renda = até 1/2 SM.
    soma = df.fam_extrema_pobreza + df.fam_pobreza + df.fam_baixa_renda
    fora = df[soma != df.fam_ate_meio_sm]
    print("linhas em que a decomposição não fecha: %d de %d" % (len(fora), len(df)))

    df = df.drop(columns="anomes").sort_values(["ano", "cod_ibge6"])
    df.to_csv(SAIDA, sep=";", index=False, encoding="utf-8")
    print("SALVO:", os.path.relpath(SAIDA, PROJ))


if __name__ == "__main__":
    main()
