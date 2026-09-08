# -*- coding: utf-8 -*-
"""Serie final do gasto com o PEI, separando as duas naturezas que a validacao revelou.

A validacao por amostra mostrou que o filtro unico misturava:
  NUCLEO   gasto que so' existe por causa do programa (gratificacao PENT/GIEI,
           formacao no modelo, material e equipamento das escolas do programa)
  ESCOLA   repasse ordinario (PNAE, PEALE, PROAFI, Excelencia, transporte) dirigido
           a uma unidade que e' EEEMTI — a escola receberia isso sendo regular

A regra abaixo opera essa distincao no corpus inteiro e e' aferida contra os 260
historicos julgados manualmente.
"""
import pandas as pd, glob, os, unicodedata

BASE = r"C:\Users\01271726297\Desktop\dissertação\Dados pesquisa\dados_empenho_seduc"
SC = os.path.dirname(os.path.abspath(__file__))
os.chdir(BASE)
COLS = ["unidadeGestora","unidade","despesa","empenho","dataNE","modEmpenho","fu","sfu","prog","PA",
        "noMes","ateoMes","tipAdmin","tipodePoder01","empenhado","reforco","anulacao","saldoEmpenho",
        "empenhosaLiquidar","liquidadosaPagar","pagamentosdoExercicio","emLiquidacao","totalaPagar",
        "liquidadonoExercicio","Ano","anoId","fonte","Mes","AteMes","historico"]
USE = ["PA","empenhado","reforco","anulacao","Ano","historico"]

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
    lambda s: "".join(c for c in unicodedata.normalize("NFKD", str(s)) if not unicodedata.combining(c)).upper())

DIC = (r"NOVO ?TEMPO|EDUCA\w{0,4} INTEGRAL|ENSINO INTEGRAL|TEMPO INTEGRAL|\bPEI\b|EEEMTI|\bPENT\b|"
       r"EDUAC\w* INTEGRAL|ESCOLA DA ESCOLHA")
# repasses que a escola recebe por ser escola, nao por ser do programa
ORDINARIO = r"\bPNAE\b|\bPEALE\b|\bPROAFI\b|EXCELENCIA|EXCELNCIA|TRANSPORTE ESCOLAR|ALIMENTACAO ESCOLAR"
# unidades que nao sao da rede estadual do PEI (escolas municipais, APAE, civico-militar)
FORA = r"\bEMEF\b|\bEMEIEF\b|\bEMEIEE\b|\bEMEI\b|ESCOLA MUNICIPAL|\bAPAE\b|FAMILIA AGRICOLA|POLICIA MILITAR|COLEGIO MILITAR|\bCTPM\b"

df["marc"] = df.H.str.contains(DIC, regex=True) | df.PA.isin(["2228", "2371"])
df["fora"] = df.H.str.contains(FORA, regex=True)
df["ordin"] = df.H.str.contains(ORDINARIO, regex=True)

def classe(r):
    if not r.marc or r.fora:
        return "—"
    return "ESCOLA" if r.ordin else "NUCLEO"

df["classe"] = df.apply(classe, axis=1)

# ---------------------------------------------------------------- afericao contra a amostra julgada
am = pd.read_csv(os.path.join(SC, "amostra_julgada.csv"), sep=";", decimal=",", encoding="utf-8-sig")
mapa = df.drop_duplicates("H").set_index("H")["classe"]
am["regra"] = am.H.map(mapa)
comp = am[am.j.isin(["ESP", "ESC", "NAO"])].copy()
comp["esperado"] = comp.j.map({"ESP": "NUCLEO", "ESC": "ESCOLA", "NAO": "—"})
acerto = (comp.regra == comp.esperado)
print("=" * 88)
print("AFERICAO DA REGRA CONTRA OS 260 HISTORICOS JULGADOS")
print("=" * 88)
print(pd.crosstab(comp.esperado, comp.regra, dropna=False).to_string())
print(f"\n  concordancia por unidade ... {acerto.mean()*100:.1f}%  ({acerto.sum()}/{len(comp)})")
print(f"  concordancia por valor ..... {comp.loc[acerto,'valor'].sum()/comp.valor.sum()*100:.1f}%")

# ---------------------------------------------------------------- serie
print("\n\n" + "=" * 88)
print("SERIE DO GASTO COM O PEI, 2019-2025 (R$ nominais, empenho liquido)")
print("=" * 88)
t = df[df.classe != "—"].pivot_table(index="classe", columns="Ano", values="liquido",
                                     aggfunc="sum", fill_value=0)
t.loc["TOTAL (leitura ampla)"] = t.sum()
seduc = df.groupby("Ano")["liquido"].sum()
t.loc["SEDUC total"] = seduc
print("\n" + t.apply(lambda c: c.map(lambda v: f"{v:,.0f}")).to_string())

print("\n  NUCLEO como % do total empenhado pela SEDUC:")
print("  " + (t.loc["NUCLEO"] / seduc * 100).round(2).to_string().replace("\n", "\n  "))
print("\n  leitura ampla como % do total empenhado pela SEDUC:")
print("  " + (t.loc["TOTAL (leitura ampla)"] / seduc * 100).round(2).to_string().replace("\n", "\n  "))

t.T.to_csv(os.path.join(SC, "serie_pei_final.csv"), sep=";", decimal=",")
print("\n[salvo] serie_pei_final.csv")
