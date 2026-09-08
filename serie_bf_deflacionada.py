# -*- coding: utf-8 -*-
"""Serie da transferencia de renda federal em RO, por municipio e mes, em R$ dez/2025.

Mesma base de deflacao usada na serie do PEI (IPCA, IBGE/SIDRA t1737 v2266,
reais de dezembro de 2025), para que as duas pontas da comparacao do Cap. 6
fiquem na mesma moeda.

A serie e' UMA politica em tres fases, e nao tres programas:
  Bolsa Familia      ate' out/2021   (dados.xlsx, janela 1)
  Auxilio Brasil     nov/2021 a fev/2023
  Bolsa Familia      a partir de mar/2023  (dados.xlsx, janela 2)

Limite declarado: o Auxilio Emergencial (abr/2020 a out/2021) nao e' coberto por
nenhuma das bases; nesses meses o BF aparece residual e subestima a transferencia
efetivamente recebida pelas familias.

Saidas em `Dados pesquisa/`:
  serie_bf_real_dez2025.csv          municipio x mes, base de tudo o mais
  bf_tabela_sintese_anual.csv        familias, valor total e medio reais por ano
  bf_tabela_municipios.csv           os maiores municipios, 2019 x 2025
  bf_tabela_concentracao.csv         participacao acumulada por ano

Uso:  python serie_bf_deflacionada.py
"""
import csv
import io
import json
import os
import urllib.request

import pandas as pd

PROJ = os.path.dirname(os.path.abspath(__file__))
DADOS = os.path.join(PROJ, "Dados pesquisa")

ANO_INI, ANO_FIM = 2019, 2025


# ------------------------------------------------------------------ IPCA ---

def ipca_indice():
    """Numero-indice do IPCA por mes (AAAAMM), do SIDRA."""
    url = ("https://apisidra.ibge.gov.br/values/t/1737/n1/all/v/2266/"
           "p/201801-202512/d/v2266%2013")
    dados = json.load(urllib.request.urlopen(url, timeout=120))[1:]
    return {d["D3C"]: float(d["V"]) for d in dados
            if d.get("V") not in (None, "...", "-")}


# --------------------------------------------------------------- leituras ---

def ler_bolsa_familia():
    """dados.xlsx veio do painel como CSV espremido numa unica coluna.

    O cabecalho e' o proprio nome da coluna; cada linha e' uma linha de CSV.
    Reparseia tudo com o modulo csv em vez de tentar separar por string.
    """
    bruto = pd.read_excel(os.path.join(DADOS, "dados.xlsx"))
    texto = bruto.columns[0] + "\n" + "\n".join(
        str(v) for v in bruto.iloc[:, 0].tolist() if str(v) != "nan")
    d = pd.read_csv(io.StringIO(texto), quoting=csv.QUOTE_MINIMAL, dtype=str)

    col = {c.lower(): c for c in d.columns}

    def pega(trecho):
        for k, original in col.items():
            if trecho in k:
                return original
        raise KeyError(trecho)

    fam1 = pega("número de famílias beneficiárias do programa bolsa família (até")
    fam2 = pega("número de famílias beneficiárias do programa bolsa família (a partir")
    val1 = pega("valor total repassado às famílias beneficiárias do programa bolsa família (até")
    val2 = pega("valor total repassado às famílias beneficiárias do programa bolsa família (a partir")

    def num(s):
        return pd.to_numeric(s.astype(str).str.replace(",", ".", regex=False)
                             .replace({"": None, "nan": None}), errors="coerce")

    saida = pd.DataFrame({
        "cod_ibge": d[pega("código")].astype(str).str.strip(),
        "municipio": d[pega("unidade territorial")].str.strip(),
        "referencia": d[pega("referência")].str.strip(),
        "familias": num(d[fam1]).fillna(num(d[fam2])),
        "valor_total": num(d[val1]).fillna(num(d[val2])),
    })
    saida["fase"] = "Bolsa Família"
    return saida


def ler_auxilio_brasil():
    d = pd.read_csv(os.path.join(DADOS, "dados auxilio brasil.csv"),
                    encoding="latin-1", dtype=str)
    col = {c.lower(): c for c in d.columns}

    def pega(trecho):
        for k, original in col.items():
            if trecho in k:
                return original
        raise KeyError(trecho)

    def num(s):
        return pd.to_numeric(s.astype(str).str.replace(",", ".", regex=False)
                             .replace({"": None, "nan": None}), errors="coerce")

    saida = pd.DataFrame({
        "cod_ibge": d[pega("código")].astype(str).str.strip(),
        "municipio": d[pega("unidade territorial")].str.strip(),
        "referencia": d[pega("referência")].str.strip(),
        "familias": num(d[pega("famílias")]),
        "valor_total": num(d[pega("valor total repassado")]),
    })
    saida["fase"] = "Auxílio Brasil"
    return saida


# ------------------------------------------------------------ consolidacao ---

def competencia(ref):
    """'08/2024' -> '202408'."""
    mes, ano = ref.split("/")
    return "%s%02d" % (ano, int(mes))


def nome_canonico(nome):
    """Uniformiza o apostrofo dos municipios '...D'Oeste'.

    As duas bases grafam o mesmo municipio de formas diferentes ('ALTA FLORESTA
    DOESTE' no painel do Bolsa Familia, 'ALTA FLORESTA D´OESTE' no do Auxilio
    Brasil). Sao 7 municipios; sem uniformizar, cada um vira duas linhas nos
    meses em que as duas bases se tocam (2021 e 2023) e a concentracao medida
    nesses anos sai subestimada.
    """
    s = str(nome).strip().upper()
    for variante in ("D´OESTE", "D'OESTE", "D’OESTE", "DOESTE"):
        s = s.replace(variante, "D'OESTE")
    return s


def montar():
    df = pd.concat([ler_bolsa_familia(), ler_auxilio_brasil()], ignore_index=True)
    df = df.dropna(subset=["referencia"])
    df["municipio"] = df["municipio"].map(nome_canonico)
    df["comp"] = df["referencia"].map(competencia)
    df["ano"] = df["comp"].str[:4].astype(int)
    df = df[(df.ano >= ANO_INI) & (df.ano <= ANO_FIM)].copy()

    # Um municipio pode aparecer nas duas bases no mesmo mes (as janelas do painel
    # se tocam na virada das fases). Fica a linha com valor repassado, que e' a da
    # fase vigente; se as duas tiverem valor, soma-se, pois sao pagamentos distintos.
    df = df[df.valor_total.notna() & (df.valor_total > 0)]
    df = (df.groupby(["cod_ibge", "municipio", "comp", "ano"], as_index=False)
            .agg(familias=("familias", "sum"),
                 valor_total=("valor_total", "sum"),
                 fase=("fase", lambda s: " + ".join(sorted(set(s))))))

    n = df.groupby("ano")["cod_ibge"].nunique()
    if not (n == 52).all():
        raise SystemExit("Municipios por ano fora de 52:\n%s" % n[n != 52])

    ipca = ipca_indice()
    base = ipca["202512"]
    faltando = sorted(set(df.comp) - set(ipca))
    if faltando:
        raise SystemExit("IPCA ausente para: %s" % faltando)
    df["fator"] = df["comp"].map(lambda c: base / ipca[c])
    df["valor_real"] = df["valor_total"] * df["fator"]
    df["valor_medio_real"] = df["valor_real"] / df["familias"]
    return df.sort_values(["comp", "municipio"])


# ---------------------------------------------------------------- tabelas ---

def sintese_anual(df):
    """Por ano: familias/mes, valor real total e valor medio real por familia.

    O valor medio e' ponderado (total repassado / total de familias), nunca a
    media das medias municipais: municipios de portes muito distintos pesariam
    igual e o numero deixaria de descrever o Estado.
    """
    g = df.groupby("ano")
    meses = g["comp"].nunique()
    t = pd.DataFrame({
        "familias_media_mes": g["familias"].sum() / meses,
        "valor_real_ano": g["valor_real"].sum(),
        "familias_x_mes": g["familias"].sum(),
    })
    t["valor_medio_real"] = t["valor_real_ano"] / t["familias_x_mes"]
    t["meses_observados"] = meses
    base19 = t.loc[ANO_INI]
    t["indice_valor_real"] = 100 * t["valor_real_ano"] / base19["valor_real_ano"]
    t["indice_valor_medio"] = 100 * t["valor_medio_real"] / base19["valor_medio_real"]
    return t.drop(columns=["familias_x_mes"]).reset_index()


def por_municipio(df, anos=(ANO_INI, ANO_FIM)):
    """Valor real transferido e participacao no Estado, nos anos escolhidos."""
    partes = []
    for ano in anos:
        d = df[df.ano == ano]
        g = d.groupby(["cod_ibge", "municipio"], as_index=False).agg(
            valor_real=("valor_real", "sum"),
            familias_media_mes=("familias", "sum"))
        g["familias_media_mes"] /= d["comp"].nunique()
        g["participacao"] = 100 * g.valor_real / g.valor_real.sum()
        g["ano"] = ano
        partes.append(g)
    t = pd.concat(partes)
    return t.sort_values(["ano", "valor_real"], ascending=[True, False])


def concentracao(df):
    """Participacao dos 1, 5 e 10 maiores municipios no valor real, por ano."""
    linhas = []
    for ano, d in df.groupby("ano"):
        g = (d.groupby("municipio")["valor_real"].sum()
               .sort_values(ascending=False))
        total = g.sum()
        linhas.append({
            "ano": ano,
            "maior_municipio": g.index[0],
            "part_maior": 100 * g.iloc[0] / total,
            "part_5_maiores": 100 * g.iloc[:5].sum() / total,
            "part_10_maiores": 100 * g.iloc[:10].sum() / total,
            "n_municipios": g.size,
        })
    return pd.DataFrame(linhas)


def main():
    df = montar()
    print("serie: %d linhas | %d municipios | %s a %s"
          % (len(df), df.municipio.nunique(), df.comp.min(), df.comp.max()))

    saidas = {
        "serie_bf_real_dez2025.csv": df,
        "bf_tabela_sintese_anual.csv": sintese_anual(df),
        "bf_tabela_municipios.csv": por_municipio(df),
        "bf_tabela_concentracao.csv": concentracao(df),
    }
    for nome, tabela in saidas.items():
        caminho = os.path.join(DADOS, nome)
        tabela.to_csv(caminho, index=False, sep=";", decimal=",",
                      encoding="utf-8", float_format="%.6f")
        print("  ->", nome, tabela.shape)

    print()
    print(sintese_anual(df).to_string(index=False))
    print()
    print(concentracao(df).to_string(index=False))


if __name__ == "__main__":
    main()
