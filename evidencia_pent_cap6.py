# -*- coding: utf-8 -*-
"""Continuidade nominal entre o Programa Escola do Novo Tempo e o PEI (Cap. 6, 6.2.2).

A Lei Complementar nº 1.214/2023 institui o PEI e cria, no art. 19, a Gratificação
de Incentivo Educacional Integral (GIEI). A execução orçamentária, porém, continua
empenhando a gratificação do programa sob o nome do programa anterior: os históricos
de 2024 e 2025 dizem "Gratificação do PENT, Programa Escola do Novo Tempo".

Os valores seguem a mesma rotina de serie_pei_deflacionada.py: empenho líquido
positivo, deflacionado pelo IPCA mês a mês pela data da nota, a preços de dezembro
de 2025. Só assim as proporções conversam com a Tabela 3 — a coluna do núcleo aqui
reproduz, exercício a exercício, o gasto específico publicado naquela tabela.

Mede, por exercício:
  - quantas notas de empenho distintas do NÚCLEO nomeiam o Novo Tempo ou o PENT;
  - quanto elas representam do gasto específico do programa;
  - quantas notas nomeiam a GIEI, a gratificação que a lei de 2023 efetivamente criou.

Uso:  python evidencia_pent_cap6.py
"""
import glob
import json
import os
import re
import urllib.request

import pandas as pd

from regra_pei import classificar, normalizar

PROJ = os.path.dirname(os.path.abspath(__file__))
DADOS = os.path.join(PROJ, "Dados pesquisa", "dados_empenho_seduc")

# o nome do programa anterior e a sigla que o portal grafa ao lado dele
PENT = r"NOVO ?TEMPO|\bPENT\b"
# a gratificação criada pelo art. 19 da LC 1.214/2023
GIEI = r"\bGIEI\b|GRATIFIC\w* DE INCENTIVO EDUCACIONAL INTEGRAL"

SIDRA = ("https://apisidra.ibge.gov.br/values/t/1737/n1/all/v/2266/"
         "p/201901-202512/d/v2266%2013")


def ipca():
    dados = json.load(urllib.request.urlopen(SIDRA, timeout=120))[1:]
    return pd.Series({d["D3C"]: float(d["V"])
                      for d in dados if d.get("V") not in (None, "...", "-")})


def colunas():
    caminho = os.path.join(DADOS, "nome_dos_campos.txt")
    with open(caminho, encoding="utf-8", errors="replace") as f:
        return re.findall(r"\[(\w+)\]", f.read())


def ler(caminho, cols):
    # usecols POR NOME: por índice o pandas devolve na ordem do arquivo e troca colunas
    use = ["empenho", "PA", "dataNE", "Ano", "Mes", "historico",
           "empenhado", "reforco", "anulacao"]
    d = pd.read_csv(caminho, sep=";", decimal=",", header=None, names=cols,
                    usecols=use, encoding="utf-8", low_memory=False)[use]
    d["PA"] = d["PA"].astype(str)
    d["liquido"] = (d["empenhado"].fillna(0) + d["reforco"].fillna(0)
                    - d["anulacao"].fillna(0))
    d = d[d.liquido > 0].copy()
    # competência: mês da nota; se ausente, cai para o campo Mes, como na série oficial
    comp = pd.to_datetime(d["dataNE"], format="%d/%m/%Y",
                          errors="coerce").dt.strftime("%Y%m")
    falta = comp.isna()
    comp[falta] = (d.loc[falta, "Ano"].astype(int).astype(str)
                   + d.loc[falta, "Mes"].fillna(6).astype(int).astype(str).str.zfill(2))
    d["comp"] = comp
    return d


def main():
    cols = colunas()
    indice = ipca()
    base = indice["202512"]
    linhas = []
    for caminho in sorted(glob.glob(os.path.join(DADOS, "Empenho_160001_*.csv"))):
        ano = int(re.search(r"(\d{4})\.csv", caminho).group(1))
        d = ler(caminho, cols)
        d["real"] = d["liquido"] * (base / d["comp"].map(indice))
        d["classe"] = classificar(d)
        nucleo = d[d["classe"] == "NUCLEO"]
        pent = nucleo[normalizar(nucleo["historico"]).str.contains(PENT, regex=True)]
        giei = normalizar(d["historico"]).str.contains(GIEI, regex=True)
        total = nucleo["real"].sum()
        linhas.append({
            "ano": ano,
            "notas_pent": pent["empenho"].nunique(),
            "valor_pent": pent["real"].sum(),
            "valor_nucleo": total,
            "share_pent": 100 * pent["real"].sum() / total if total else 0.0,
            "notas_giei": int(d.loc[giei, "empenho"].nunique()),
            "pa_pent": "/".join(sorted(pent["PA"].dropna().str.strip().unique())[:3]),
        })
    t = pd.DataFrame(linhas)
    print("Continuidade nominal Novo Tempo -> PEI nos empenhos da UG 160001")
    print("(empenho líquido deflacionado pelo IPCA, R$ de dezembro de 2025)\n")
    print("%-6s %7s %16s %16s %8s %6s  %s" % (
        "ano", "notas", "PENT", "núcleo (Tab. 3)", "%", "GIEI", "PA"))
    for r in t.itertuples():
        print("%-6d %7d %16.2f %16.2f %7.1f%% %6d  %s" % (
            r.ano, r.notas_pent, r.valor_pent, r.valor_nucleo, r.share_pent,
            r.notas_giei, r.pa_pent))
    saida = os.path.join(PROJ, "Dados pesquisa", "pei_continuidade_pent.csv")
    t.to_csv(saida, sep=";", decimal=",", index=False, encoding="utf-8")
    print("\n  ->", os.path.relpath(saida, PROJ))


if __name__ == "__main__":
    main()
