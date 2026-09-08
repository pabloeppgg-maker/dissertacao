# -*- coding: utf-8 -*-
"""Sorteia a amostra estratificada para validar o classificador do gasto do PEI.

Unidade amostral: HISTORICO DISTINTO (a decisao depende so' do texto e do PA),
com o valor empenhado agregado como peso. Estratos:

  P_alto / P_med / P_baixo  — classificados como PEI, por faixa de valor
  N_susp                    — NAO classificados, mas com termo correlato ao
                              programa (onde moram os falsos negativos)
  N_resto                   — demais nao classificados

Precisao sai dos estratos P; recall exige os estratos N (um falso negativo so'
aparece la'). Os pesos de estrato entram na estimativa final.
"""
import pandas as pd, glob, os, unicodedata, numpy as np

BASE = r"C:\Users\01271726297\Desktop\dissertação\Dados pesquisa\dados_empenho_seduc"
SAIDA = os.path.dirname(os.path.abspath(__file__))
os.chdir(BASE)
rng = np.random.default_rng(20260810)

COLS = ["unidadeGestora","unidade","despesa","empenho","dataNE","modEmpenho","fu","sfu","prog","PA",
        "noMes","ateoMes","tipAdmin","tipodePoder01","empenhado","reforco","anulacao","saldoEmpenho",
        "empenhosaLiquidar","liquidadosaPagar","pagamentosdoExercicio","emLiquidacao","totalaPagar",
        "liquidadonoExercicio","Ano","anoId","fonte","Mes","AteMes","historico"]
USE = ["PA","empenhado","reforco","anulacao","Ano","fonte","historico"]

frames = []
for f in sorted(glob.glob("Empenho_160001_*.csv")):
    d = pd.read_csv(f, sep=";", names=COLS, encoding="utf-8", decimal=",",
                    low_memory=False, usecols=[COLS.index(c) for c in USE])
    d.columns = USE
    frames.append(d)
df = pd.concat(frames, ignore_index=True)
df["PA"] = df["PA"].astype(str)
df["liquido"] = df["empenhado"].fillna(0) + df["reforco"].fillna(0) - df["anulacao"].fillna(0)
df = df[df.liquido > 0].copy()
df["H"] = df["historico"].fillna("").map(
    lambda s: "".join(c for c in unicodedata.normalize("NFKD", str(s)) if not unicodedata.combining(c)).upper().strip())

DIC = r"NOVO TEMPO|EDUCACAO INTEGRAL|ENSINO INTEGRAL|TEMPO INTEGRAL|\bPEI\b|EEEMTI|\bPENT\b"
SUSP = r"INTEGRAL|FOMENTO|\bEMTI\b|PROTAGONISMO|PROJETO DE VIDA|SOCIOEMOCIONA|ESCOLA DA ESCOLHA|NIVELAMENTO|TUTORIA|ELETIVA|\bMMP\b|GUIAS DE APRENDIZAGEM|ESTUDO ORIENTADO"

df["pred"] = df.H.str.contains(DIC, regex=True) | df.PA.isin(["2228", "2371"])
df["susp"] = df.H.str.contains(SUSP, regex=True)

# Unidade = (historico distinto x predicao). O mesmo texto pode cair dentro e fora
# do conjunto predito, porque a regra tambem olha o PA; separar mantem a soma dos
# estratos P igual ao gasto identificado que se quer validar.
u = (df.groupby(["H", "pred"])
       .agg(valor=("liquido", "sum"), n_emp=("liquido", "size"),
            susp=("susp", "max"), PA=("PA", lambda s: s.mode().iloc[0]),
            ano=("Ano", lambda s: int(s.mode().iloc[0])),
            fonte=("fonte", lambda s: str(s.mode().iloc[0])))
       .reset_index())

pos = u[u.pred]
q1, q2 = pos.valor.quantile([0.5, 0.9])
estratos = {
    "P_alto":  pos[pos.valor > q2],
    "P_med":   pos[(pos.valor > q1) & (pos.valor <= q2)],
    "P_baixo": pos[pos.valor <= q1],
    "N_susp":  u[(~u.pred) & (u.susp)],
    "N_resto": u[(~u.pred) & (~u.susp)],
}
alvo = {"P_alto": 60, "P_med": 50, "P_baixo": 40, "N_susp": 70, "N_resto": 40}

linhas = []
print(f"{'estrato':<9} {'universo':>9} {'R$ do estrato':>18} {'amostra':>8}")
print("-" * 50)
for nome, sub in estratos.items():
    n = min(alvo[nome], len(sub))
    idx = rng.choice(len(sub), size=n, replace=False)
    s = sub.iloc[idx].copy()
    s["estrato"] = nome
    s["N_estrato"] = len(sub)
    s["V_estrato"] = sub.valor.sum()
    linhas.append(s)
    print(f"{nome:<9} {len(sub):>9,} {sub.valor.sum():>18,.0f} {n:>8}")

am = pd.concat(linhas, ignore_index=True)
am["julgamento"] = ""     # preencher: PEI / NAO / DUVIDA
am["id"] = range(1, len(am) + 1)
am = am[["id","estrato","ano","PA","fonte","n_emp","valor","N_estrato","V_estrato","julgamento","H"]]
am.to_csv(os.path.join(SAIDA, "amostra_validacao.csv"), sep=";", decimal=",", index=False, encoding="utf-8-sig")
print(f"\ntotal amostrado: {len(am)}  ->  amostra_validacao.csv")
