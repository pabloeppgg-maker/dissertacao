# -*- coding: utf-8 -*-
"""Seção 6.2.3: confronto entre a transferência de renda federal e o gasto
específico com a educação integral em Rondônia, 2019-2025, em R$ de dez/2025.

Lê as duas séries já publicadas no Cap. 6 (Tabelas 1 e 4) e não recalcula nada:
  - bf_tabela_sintese_anual.csv  (serie_bf_deflacionada.py)  -> Tabela 1
  - serie_pei_real_dez2025.csv   (serie_pei_deflacionada.py) -> Tabela 4
Gera a tabela do confronto (CSV) e o gráfico em índice (2019 = 100).

Desde 02/12/2026 soma também a GIEI paga em folha (SEGEP, processo SEI
0031.009139/2026-07; folha_segep_gratificacoes.py), que não aparece em nenhum
empenho: colunas "com_giei" e linha tracejada no gráfico (2024-2025).

Paleta: slots categóricos 1 e 2 já usados no Cap. 6 (azul e laranja).
A faixa cinza marca 2020-2021, exercícios sob a lacuna do Auxílio Emergencial;
a linha tracejada, entre 2023 e 2024, marca a LC nº 1.214, de 21/12/2023.
"""
import os
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

RAIZ = os.path.dirname(os.path.abspath(__file__))
DADOS = os.path.join(RAIZ, "Dados pesquisa")
DEST = os.path.join(DADOS, "graficos_pei")
os.makedirs(DEST, exist_ok=True)

bf = pd.read_csv(os.path.join(DADOS, "bf_tabela_sintese_anual.csv"), sep=";", decimal=",", index_col=0)
ei = pd.read_csv(os.path.join(DADOS, "serie_pei_real_dez2025.csv"), sep=";", decimal=",", index_col=0)

d = pd.DataFrame({
    "bf_milhoes": bf["valor_real_ano"] / 1e6,
    "ei_especifico_milhoes": ei["NUCLEO"] / 1e6,
    "ei_ampla_milhoes": ei["AMPLA (núcleo + escola)"] / 1e6,
    "seduc_total_milhoes": ei["SEDUC total"] / 1e6,
})
d.index = d.index.astype(int)
fa = pd.read_csv(os.path.join(DADOS, "folha_segep", "folha_resumo_anual.csv"), sep=";", decimal=",")
giei = fa[fa.programa == "GIEI"].set_index("ano")["valor_real_dez2025"] / 1e6
d["giei_folha_milhoes"] = giei.reindex(d.index).fillna(0)
d["ei_com_giei_milhoes"] = d.ei_especifico_milhoes + d.giei_folha_milhoes
d["razao_bf_ei_com_giei"] = d.bf_milhoes / d.ei_com_giei_milhoes
d["razao_bf_ei_ampla_com_giei"] = d.bf_milhoes / (d.ei_ampla_milhoes + d.giei_folha_milhoes)
d["indice_ei_com_giei"] = 100 * d.ei_com_giei_milhoes / d.ei_com_giei_milhoes[2019]
d["razao_bf_ei"] = d.bf_milhoes / d.ei_especifico_milhoes
d["razao_bf_ei_ampla"] = d.bf_milhoes / d.ei_ampla_milhoes
d["indice_bf"] = 100 * d.bf_milhoes / d.bf_milhoes[2019]
d["indice_ei"] = 100 * d.ei_especifico_milhoes / d.ei_especifico_milhoes[2019]
d["bf_sobre_seduc_pct"] = 100 * d.bf_milhoes / d.seduc_total_milhoes

csv = os.path.join(DADOS, "confronto_bf_pei.csv")
d.to_csv(csv, sep=";", decimal=",", index_label="Ano")
print("[tabela]", csv)
print(d.round(2).to_string())
print("acumulado 2019-2025: BF %.1f mi; EI %.2f mi; razão %.1f" % (
    d.bf_milhoes.sum(), d.ei_especifico_milhoes.sum(),
    d.bf_milhoes.sum() / d.ei_especifico_milhoes.sum()))
print("acumulado com a GIEI: EI %.2f mi; razão %.1f" % (
    d.ei_com_giei_milhoes.sum(), d.bf_milhoes.sum() / d.ei_com_giei_milhoes.sum()))

# ---------------------------------------------------------------- gráfico
AZUL, LARANJA = "#2a78d6", "#eb6834"
TINTA2, MUTED = "#52514e", "#898781"
GRID, EIXO, FAIXA = "#e1e0d9", "#c3c2b7", "#f1f0ea"

plt.rcParams["font.family"] = ["Arial", "DejaVu Sans"]
fig, ax = plt.subplots(figsize=(8.6, 4.9), dpi=300)
fig.patch.set_facecolor("white")
ax.set_facecolor("white")
anos = d.index.tolist()

ax.axvspan(2019.6, 2021.4, color=FAIXA, zorder=0)
ax.text(2020.5, 585, "Lacuna do\nAuxílio Emergencial", ha="center", va="top",
        fontsize=8.2, color=MUTED)
ax.axvline(2023.5, color=EIXO, linestyle=(0, (4, 3)), linewidth=1, zorder=1)
ax.text(2023.56, 420, "LC nº 1.214,\ndez. 2023", ha="left", va="top", fontsize=8.2, color=MUTED)
ax.axhline(100, color=EIXO, linewidth=0.9, zorder=1)

# GIEI paga em folha (fora dos empenhos), só existe a partir de abr/2024
anos_g = [2023, 2024, 2025]
vg = d.loc[anos_g, "indice_ei_com_giei"].tolist()
ax.plot(anos_g, vg, color=LARANJA, linewidth=1.8, linestyle=(0, (4, 2.5)), marker="o",
        markersize=4, markerfacecolor="white", zorder=3,
        label="Educação integral com a GIEI paga em folha")
for x, y in zip(anos_g[1:], vg[1:]):
    ax.annotate(f"{y:,.0f}".replace(",", "."), (x, y), textcoords="offset points",
                xytext=(0, 9), ha="center", va="bottom", fontsize=8.3, color=LARANJA, zorder=4)

linhas = []
for serie, cor, rotulo in (("indice_bf", AZUL, "Transferência de renda federal"),
                           ("indice_ei", LARANJA, "Gasto específico com a educação integral")):
    v = d[serie].tolist()
    ax.plot(anos, v, color=cor, linewidth=2.2, marker="o", markersize=4.5, zorder=3, label=rotulo)
    for x, y in zip(anos, v):
        if serie == "indice_bf" and x in (2020, 2021):
            # abaixo da linha laranja e acima do eixo: rótulo à direita do ponto
            ax.annotate(f"{y:,.0f}".replace(",", "."), (x, y), textcoords="offset points",
                        xytext=(8, -2), ha="left", va="center", fontsize=8.3, color=cor, zorder=4)
            continue
        dy = 9 if serie == "indice_bf" else -9
        if serie == "indice_ei" and x in (2020, 2021):
            dy = 9
        ax.annotate(f"{y:,.0f}".replace(",", "."), (x, y), textcoords="offset points",
                    xytext=(0, dy), ha="center",
                    va="bottom" if dy > 0 else "top", fontsize=8.3, color=cor, zorder=4)

ax.set_axisbelow(True)
ax.yaxis.grid(True, color=GRID, linewidth=0.8)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
ax.spines["left"].set_color(EIXO); ax.spines["bottom"].set_color(EIXO)
ax.tick_params(colors=MUTED, labelsize=9.2, length=0)
ax.set_xticks(anos)
ax.set_xlim(2018.6, 2025.4)
ax.set_ylim(0, 640)
ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:,.0f}".replace(",", ".")))
ax.set_ylabel("Índice, 2019 = 100 (valores reais)", fontsize=9.4, color=TINTA2, labelpad=9)
h, l = ax.get_legend_handles_labels()
ordem = [l.index(x) for x in ("Transferência de renda federal", "Gasto específico com a educação integral",
                              "Educação integral com a GIEI paga em folha")]
ax.legend([h[i] for i in ordem], [l[i] for i in ordem], frameon=False, fontsize=9.0, loc="upper left",
          bbox_to_anchor=(0, 1.19), ncol=2, handlelength=1.8, borderpad=0, columnspacing=1.4, labelcolor=TINTA2)

fig.subplots_adjust(left=0.085, right=0.985, top=0.82, bottom=0.10)
saida = os.path.join(DEST, "confronto_bf_pei_indice.png")
fig.savefig(saida, dpi=300, facecolor="white", bbox_inches="tight")
print("[figura]", saida)

# ------------------------------------------- gasto por estudante (Tabela 9)
# Matrículas em tempo integral (Anos Finais + Ensino Médio) nas 20 escolas da
# rede de 2026, extraídas do Censo Escolar por matriculas_escolas_programa_censo.py.
m = pd.read_csv(os.path.join(DADOS, "matriculas_escolas_programa_2019_2025.csv"),
                sep=";", decimal=",")
m["integral"] = m["QT_MAT_FUND_AF_INT"].fillna(0) + m["QT_MAT_MED_INT"].fillna(0)
e = m.groupby("ano")[["integral", "QT_MAT_MED_INT"]].sum()
e["escolas_com_integral"] = m[m.integral > 0].groupby("ano").co_entidade.nunique()
e["gasto_especifico"] = ei["NUCLEO"]
e["por_estudante"] = e.gasto_especifico / e.integral
e["por_estudante_em"] = e.gasto_especifico / e.QT_MAT_MED_INT
e["indice_por_estudante"] = 100 * e.por_estudante / e.por_estudante[2019]
e["giei_folha"] = d.giei_folha_milhoes * 1e6
e["gasto_com_giei"] = e.gasto_especifico + e.giei_folha
e["por_estudante_com_giei"] = e.gasto_com_giei / e.integral
e["por_estudante_em_com_giei"] = e.gasto_com_giei / e.QT_MAT_MED_INT
csv2 = os.path.join(DADOS, "gasto_por_estudante_pei.csv")
e.to_csv(csv2, sep=";", decimal=",", index_label="Ano")
print("[tabela]", csv2)
print(e.round(1).to_string())
