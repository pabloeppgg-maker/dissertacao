"""Folha das gratificacoes da educacao integral (SEGEP, processo SEI 0031.009139/2026-07).

Le as duas planilhas enviadas pela SEGEP em 27/11/2026 (GIEI, abr/2024-nov/2026; PENT, jan-nov/2026),
padroniza, deflaciona pelo IPCA a precos de dez/2025 (mesma base da serie do PEI) e simula
a Tabela 9 (gasto especifico por estudante) somando a GIEI, que nao aparece nos empenhos.

Saidas em Dados pesquisa/folha_segep/:
  folha_gratificacoes_ei.csv      uma linha por mes x lotacao x cargo x rubrica
  folha_resumo_anual.csv          programa x ano: valor nominal, real e servidores/mes
  folha_resumo_mensal.csv         programa x mes
  gasto_por_estudante_com_giei.csv  Tabela 9 refeita com a GIEI somada (2024-2025)

Observacoes:
- "servidores" e a coluna "Quant. de matriculas" da SEGEP, por rubrica. Quem recebe a
  rubrica de diferenca (417, 2147) tambem recebe a base; por isso servidores_mes exclui as diferencas.
- 2026 fica sem valor real (o IPCA do arquivo vai ate dez/2025) e fora do recorte da dissertacao.
"""
from pathlib import Path
import pandas as pd

RAIZ = Path(__file__).resolve().parent
DADOS = RAIZ / "Dados pesquisa"
PASTA = DADOS / "folha_segep"
ORIG = PASTA / "originais"

ARQUIVOS = {
    "GIEI": ORIG / "[3]-79185125_Planilha.csv",
    "PENT": ORIG / "[4]-79185193_Planilha.csv",
}
COLS = ["mes_ref", "cod_lotacao", "lotacao", "servidores", "cargo", "cod_verba", "verba", "valor"]
FONTE = {  # leitura da lotacao de folha; a fonte exata foi pedida a SEDUC (itens 4 e 5)
    "SEDUC/Fundeb-Efetivos": "FUNDEB",
    "SEDUC - TECNICOS EMERGENCIAL": "Nao informada (emergenciais)",
    "SEDUC - TESOURO - PROFISSIONAIS": "Tesouro",
    "SEDUC - VERBAS RESCISORIAS E INDENIZATORIAS": "Nao informada (rescisorias)",
}


def ler(prog, arq):
    d = pd.read_csv(arq, sep=";", encoding="latin1", dtype=str).dropna(axis=1, how="all")
    d.columns = COLS
    d = d.apply(lambda s: s.str.strip())
    d["valor"] = d.valor.str.replace(".", "", regex=False).str.replace(",", ".").astype(float)
    d["servidores"] = d.servidores.astype(int)
    d["programa"] = prog
    d["diferenca"] = d.verba.str.contains("DIF")
    d["fonte_lotacao"] = d.lotacao.map(FONTE)
    d["competencia"] = d.mes_ref.str[:4] + "-" + d.mes_ref.str[4:]
    d["ano"] = d.mes_ref.str[:4].astype(int)
    return d


folha = pd.concat([ler(p, a) for p, a in ARQUIVOS.items()], ignore_index=True)
assert folha.fonte_lotacao.notna().all(), folha.lotacao[folha.fonte_lotacao.isna()].unique()

ipca = pd.read_csv(DADOS / "ipca_indice_dez2025.csv", sep=";", dtype={"comp": str})
fator = (100 / ipca.set_index("comp").indice)
folha["fator_ipca_dez2025"] = folha.mes_ref.map(fator)
folha["valor_real_dez2025"] = folha.valor * folha.fator_ipca_dez2025

ordem = ["programa", "competencia", "ano", "cod_lotacao", "lotacao", "fonte_lotacao", "cargo",
         "cod_verba", "verba", "diferenca", "servidores", "valor", "fator_ipca_dez2025", "valor_real_dez2025"]
folha = folha[ordem].sort_values(["programa", "competencia", "cod_verba", "cargo"])
folha.to_csv(PASTA / "folha_gratificacoes_ei.csv", sep=";", decimal=",", index=False, encoding="utf-8-sig")

mensal = (folha.groupby(["programa", "competencia", "ano"])
          .agg(valor=("valor", "sum"), valor_real_dez2025=("valor_real_dez2025", lambda s: s.sum(min_count=1)))
          .join(folha[~folha.diferenca].groupby(["programa", "competencia", "ano"]).servidores.sum()
                .rename("servidores_mes")).reset_index())
mensal.to_csv(PASTA / "folha_resumo_mensal.csv", sep=";", decimal=",", index=False, encoding="utf-8-sig")

anual = (mensal.groupby(["programa", "ano"])
         .agg(meses=("competencia", "nunique"), valor=("valor", "sum"),
              valor_real_dez2025=("valor_real_dez2025", lambda s: s.sum(min_count=1)),
              servidores_mes_medio=("servidores_mes", "mean")).reset_index())
fl = folha.pivot_table(index=["programa", "ano"], columns="fonte_lotacao", values="valor", aggfunc="sum")
anual = anual.merge((fl.div(fl.sum(axis=1), axis=0) * 100).add_prefix("pct_").reset_index(), on=["programa", "ano"])
anual.to_csv(PASTA / "folha_resumo_anual.csv", sep=";", decimal=",", index=False, encoding="utf-8-sig")

# Simulacao da Tabela 9: gasto especifico (empenhos) + GIEI (folha), R$ dez/2025
t9 = pd.read_csv(DADOS / "gasto_por_estudante_pei.csv", sep=";", decimal=",")
giei = anual[anual.programa == "GIEI"].set_index("ano").valor_real_dez2025
t9["giei_folha"] = t9.Ano.map(giei).fillna(0)
t9["gasto_com_giei"] = t9.gasto_especifico + t9.giei_folha
t9["por_estudante_com_giei"] = t9.gasto_com_giei / t9.integral
t9["por_estudante_em_com_giei"] = t9.gasto_com_giei / t9.QT_MAT_MED_INT
base = t9.loc[t9.Ano == 2019, "por_estudante_com_giei"].iat[0]
t9["indice_com_giei"] = t9.por_estudante_com_giei / base * 100
t9.to_csv(PASTA / "gasto_por_estudante_com_giei.csv", sep=";", decimal=",", index=False, encoding="utf-8-sig")

pd.set_option("display.width", 200)
print("RESUMO ANUAL (R$ nominais e R$ dez/2025)")
print(anual.round(1).to_string(index=False))
print("\nTABELA 9 COM A GIEI (R$ dez/2025)")
print(t9[["Ano", "gasto_especifico", "giei_folha", "gasto_com_giei", "por_estudante",
          "por_estudante_com_giei", "indice_por_estudante", "indice_com_giei"]].round(0).to_string(index=False))
v23 = t9.set_index("Ano")
for col in ("gasto_especifico", "gasto_com_giei"):
    print(f"variacao 2023-2025 ({col}): {(v23.at[2025, col] / v23.at[2023, col] - 1) * 100:.1f}%")
