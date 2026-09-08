# -*- coding: utf-8 -*-
"""Gráfico 3 do Cap. 6 — composição do gasto com o PEI, 2019-2025, em R$ de dez/2025.

Barras empilhadas: a mensagem é a INVERSÃO da composição. O total parece estável,
mas o gasto específico do programa encolhe enquanto o repasse ordinário às escolas
cresce. Linhas separadas mostrariam as duas séries; empilhadas mostram que uma
substitui a outra dentro do mesmo total.

Paleta: slots categóricos 1 e 2, validados com validate_palette.js contra fundo
branco (documento impresso). Gap de 2px entre segmentos, rótulos diretos no
segmento do núcleo, grid recessivo.
"""
import pandas as pd, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

DEST = r"C:\Users\01271726297\Desktop\dissertação\Dados pesquisa\graficos_pei"
os.makedirs(DEST, exist_ok=True)
src = r"C:\Users\01271726297\Desktop\dissertação\Dados pesquisa\serie_pei_real_dez2025.csv"
d = pd.read_csv(src, sep=";", decimal=",", index_col=0)

anos = d.index.astype(int).tolist()
nucleo = (d["NUCLEO"] / 1e6).tolist()
escola = (d["ESCOLA"] / 1e6).tolist()

AZUL, LARANJA = "#2a78d6", "#eb6834"
TINTA, TINTA2, MUTED = "#0b0b0b", "#52514e", "#898781"
GRID, EIXO = "#e1e0d9", "#c3c2b7"

plt.rcParams["font.family"] = ["Arial", "DejaVu Sans"]
fig, ax = plt.subplots(figsize=(8.6, 4.9), dpi=300)
fig.patch.set_facecolor("white")
ax.set_facecolor("white")

L = 0.62
b1 = ax.bar(anos, nucleo, width=L, color=AZUL, label="Gasto específico do programa", zorder=3)
# 'linewidth' branco entre os segmentos = o gap de 2px da spec
b2 = ax.bar(anos, escola, width=L, bottom=nucleo, color=LARANJA, zorder=3,
            label="Repasse ordinário às escolas do programa",
            edgecolor="white", linewidth=1.6)
for b in b1:
    b.set_edgecolor("white"); b.set_linewidth(1.6)

for x, v in zip(anos, nucleo):
    ax.text(x, v / 2, f"{v:,.1f}".replace(".", ","), ha="center", va="center",
            fontsize=8.6, color="white", fontweight="bold", zorder=4)
for x, vn, ve in zip(anos, nucleo, escola):
    ax.text(x, vn + ve + 0.55, f"{vn+ve:,.1f}".replace(".", ","), ha="center", va="bottom",
            fontsize=8.3, color=TINTA2, zorder=4)

ax.set_axisbelow(True)
ax.yaxis.grid(True, color=GRID, linewidth=0.8)
ax.xaxis.grid(False)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
ax.spines["left"].set_color(EIXO); ax.spines["bottom"].set_color(EIXO)
ax.tick_params(colors=MUTED, labelsize=9.2, length=0)
ax.set_xticks(anos)
ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:,.0f}".replace(".", ",")))
ax.set_ylabel("R$ milhões (dez/2025)", fontsize=9.4, color=TINTA2, labelpad=9)
ax.set_ylim(0, max(n + e for n, e in zip(nucleo, escola)) * 1.16)

ax.legend(frameon=False, fontsize=9.2, loc="upper left", bbox_to_anchor=(0, 1.13),
          ncol=2, handlelength=1.1, handleheight=1.1, borderpad=0, columnspacing=1.4,
          labelcolor=TINTA2)

fig.subplots_adjust(left=0.085, right=0.985, top=0.86, bottom=0.10)
saida = os.path.join(DEST, "composicao_gasto_pei_2019_2025.png")
fig.savefig(saida, dpi=300, facecolor="white", bbox_inches="tight")
print("[figura]", saida)
print(d[["NUCLEO", "ESCOLA"]].apply(lambda c: c.map(lambda v: f"{v/1e6:,.2f}")).to_string())
