# -*- coding: utf-8 -*-
"""Serie do gasto com o PEI em valores reais de dezembro de 2025.

Mesma base de deflacao ja' usada no 6.1.1 para a transferencia de renda: IPCA
(IBGE, SIDRA t1737 v2266), reais de dezembro de 2025 — assim as duas pontas da
comparacao do Cap. 6 ficam na mesma moeda.

Cada empenho e' deflacionado pelo MES da nota (campo dataNE), nao pela media do
ano: os empenhos se concentram em meses especificos (a folha do PENT e' mensal,
as aquisicoes se concentram no fim do exercicio), e a media anual introduziria
erro justamente nos anos de inflacao alta.

Duas leituras, conforme decidido:
  NUCLEO  (principal) gasto que so' existe por causa do programa
  AMPLA   nucleo + repasse ordinario dirigido as escolas do programa
"""
import pandas as pd, numpy as np, glob, os, sys, unicodedata, urllib.request, json

PROJ = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, PROJ)          # o os.chdir abaixo tiraria regra_pei do alcance
BASE = os.path.join(PROJ, "Dados pesquisa", "dados_empenho_seduc")
DEST = os.path.join(PROJ, "Dados pesquisa")
os.chdir(BASE)

COLS = ["unidadeGestora","unidade","despesa","empenho","dataNE","modEmpenho","fu","sfu","prog","PA",
        "noMes","ateoMes","tipAdmin","tipodePoder01","empenhado","reforco","anulacao","saldoEmpenho",
        "empenhosaLiquidar","liquidadosaPagar","pagamentosdoExercicio","emLiquidacao","totalaPagar",
        "liquidadonoExercicio","Ano","anoId","fonte","Mes","AteMes","historico"]
USE = ["PA","empenho","dataNE","empenhado","reforco","anulacao","Ano","Mes","historico"]

# ------------------------------------------------------------------ IPCA
def ipca_indice():
    url = ("https://apisidra.ibge.gov.br/values/t/1737/n1/all/v/2266/"
           "p/201901-202512/d/v2266%2013")
    dados = json.load(urllib.request.urlopen(url, timeout=120))[1:]
    s = {d["D3C"]: float(d["V"]) for d in dados if d.get("V") not in (None, "...", "-")}
    return pd.Series(s, name="indice")

ipca = ipca_indice()
BASE_DEZ25 = ipca["202512"]
print(f"IPCA numero-indice: {len(ipca)} meses | base dez/2025 = {BASE_DEZ25:,.2f}")

# ------------------------------------------------------------------ empenhos
frames = []
for f in sorted(glob.glob("Empenho_160001_*.csv")):
    # usecols POR NOME: com usecols por indice o pandas devolve as colunas na ordem
    # do arquivo, e renomea-las na ordem da lista troca os campos de lugar.
    d = pd.read_csv(f, sep=";", names=COLS, encoding="utf-8", decimal=",",
                    low_memory=False, usecols=USE)[USE]
    frames.append(d)
df = pd.concat(frames, ignore_index=True)
df["PA"] = df["PA"].astype(str)
df["liquido"] = df["empenhado"].fillna(0) + df["reforco"].fillna(0) - df["anulacao"].fillna(0)
df = df[df.liquido > 0].copy()
df["H"] = df["historico"].fillna("").map(
    lambda s: "".join(c for c in unicodedata.normalize("NFKD", str(s)) if not unicodedata.combining(c)).upper())

# competencia: mes da nota de empenho; se ausente/invalida, cai para o campo Mes
dt = pd.to_datetime(df["dataNE"], format="%d/%m/%Y", errors="coerce")
comp = dt.dt.strftime("%Y%m")
falta = comp.isna()
comp[falta] = (df.loc[falta, "Ano"].astype(int).astype(str)
               + df.loc[falta, "Mes"].fillna(6).astype(int).astype(str).str.zfill(2))
df["comp"] = comp
print(f"empenhos sem dataNE valida (usaram o campo Mes): {int(falta.sum()):,}")

df["fator"] = BASE_DEZ25 / df["comp"].map(ipca)
sem_fator = df.fator.isna().sum()
if sem_fator:
    print(f"AVISO: {sem_fator:,} empenhos sem indice para a competencia — excluidos da serie real")
df["real"] = df.liquido * df.fator

# ------------------------------------------------------------------ classificacao
# regra unica em regra_pei.py (validada por amostra: 96,3% de concordancia em valor)
from regra_pei import classificar
df["classe"] = classificar(df)

# ------------------------------------------------------------------ serie
t = (df[df.classe != "—"]
     .pivot_table(index="classe", columns="Ano", values="real", aggfunc="sum", fill_value=0))
t.loc["AMPLA (núcleo + escola)"] = t.sum()
seduc = df.groupby("Ano")["real"].sum()
t.loc["SEDUC total"] = seduc

print("\n" + "=" * 96)
print("GASTO COM O PEI EM R$ DE DEZEMBRO DE 2025 (empenho líquido deflacionado pelo IPCA)")
print("=" * 96)
print("\n" + t.apply(lambda c: c.map(lambda v: f"{v:,.0f}")).to_string())

print("\nNÚCLEO como % do empenhado pela SEDUC:")
print((t.loc["NUCLEO"] / seduc * 100).round(2).to_string())
print("\nvariação real do NÚCLEO, 2021 = 100:")
print((t.loc["NUCLEO"] / t.loc["NUCLEO"][2021] * 100).round(1).to_string())

saida = t.T
saida.index.name = "Ano"
saida.to_csv(os.path.join(DEST, "serie_pei_real_dez2025.csv"), sep=";", decimal=",")
print(f"\n[salvo] {os.path.join(DEST, 'serie_pei_real_dez2025.csv')}")
