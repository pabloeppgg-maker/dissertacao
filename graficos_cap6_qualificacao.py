# -*- coding: utf-8 -*-
"""Gráficos adicionais da seção 6.2 pedidos para a qualificação (11/09/2026).

O orientador pediu que 6.2.1 e 6.2.2 tenham "bastante gráficos e tabelas"
(áudio de 07/09/2026). Estes três dão forma visual a dados que já estavam nas
Tabelas 1, 2 e 3, sem introduzir número novo.

Gráfico 1 — volume real anual transferido e famílias atendidas (dois painéis).
Gráfico 4 — concentração territorial: Porto Velho, 5 e 10 maiores, 2019-2025.
Gráfico 8 — participação do gasto específico do PEI no total empenhado pela SEDUC.

Paleta, fontes e eixos são os de graficos_bf_cap6.py.

Uso:  python graficos_cap6_qualificacao.py
"""
import os

import matplotlib
import pandas as pd

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

from graficos_bf_cap6 import (AZUL, LARANJA, VERDE, TINTA, TINTA2, MUTED, EIXO,
                              LACUNA, DADOS, PROJ, eixos_limpos, virgula)

DEST_BF = os.path.join(DADOS, "graficos_bf")
DEST_PEI = os.path.join(DADOS, "graficos_pei")


def grafico_volume_familias(sintese):
    """Volume real anual (barras) e famílias atendidas (linha), em painéis
    separados: escalas incomparáveis não dividem eixo."""
    anos = sintese["ano"].tolist()
    volume = (sintese["valor_real_ano"] / 1e6).tolist()
    familias = (sintese["familias_media_mes"] / 1e3).tolist()

    fig, (a1, a2) = plt.subplots(2, 1, figsize=(8.6, 6.2), dpi=300, sharex=True,
                                 gridspec_kw={"height_ratios": [1.15, 1]})
    fig.patch.set_facecolor("white")
    for ax in (a1, a2):
        eixos_limpos(ax)
        ax.axvspan(LACUNA[0] - 0.5, LACUNA[1] + 0.5, color=MUTED, alpha=0.10, zorder=1)

    barras = a1.bar(anos, volume, width=0.62, color=AZUL, zorder=3)
    for b in barras:
        b.set_edgecolor("white"); b.set_linewidth(1.4)
    for x, v in zip(anos, volume):
        a1.annotate(virgula("%.0f" % v), (x, v), textcoords="offset points",
                    xytext=(0, 5), ha="center", fontsize=9, color=TINTA2)
    a1.set_ylabel("Valor real transferido\n(R$ milhões de dez/2025)",
                  fontsize=9.5, color=TINTA2, labelpad=8)
    a1.margins(y=0.18)
    a1.annotate("Auxílio Emergencial:\ndado subestima a transferência",
                xy=(2020.5, max(volume) * 0.62), ha="center", va="center",
                fontsize=8, color=MUTED)

    a2.plot(anos, familias, color=LARANJA, linewidth=2, zorder=3)
    a2.scatter(anos, familias, s=30, color=LARANJA, zorder=4,
               edgecolor="white", linewidth=1.4)
    for x, v in zip(anos, familias):
        a2.annotate(virgula("%.1f" % v), (x, v), textcoords="offset points",
                    xytext=(0, 8), ha="center", fontsize=9, color=TINTA2)
    a2.set_ylabel("Famílias atendidas\n(mil, média mensal)",
                  fontsize=9.5, color=TINTA2, labelpad=8)
    a2.set_ylim(0, max(familias) * 1.3)
    a2.set_xticks(anos)
    a2.xaxis.set_major_formatter(FuncFormatter(lambda v, _: "%d" % v))

    fig.tight_layout()
    saida = os.path.join(DEST_BF, "11_volume_anual_e_familias.png")
    fig.savefig(saida, facecolor="white", bbox_inches="tight")
    plt.close(fig)
    return saida


def grafico_concentracao_serie(conc):
    """Os três cortes da Tabela 2 no tempo; rótulo direto no fim de cada linha."""
    anos = conc["ano"].tolist()
    series = [
        ("Dez maiores municípios", AZUL, conc["part_10_maiores"].tolist()),
        ("Cinco maiores municípios", LARANJA, conc["part_5_maiores"].tolist()),
        ("Porto Velho", VERDE, conc["part_maior"].tolist()),
    ]
    fig, ax = plt.subplots(figsize=(8.6, 4.8), dpi=300)
    fig.patch.set_facecolor("white")
    eixos_limpos(ax)
    for nome, cor, valores in series:
        ax.plot(anos, valores, color=cor, linewidth=2, zorder=3)
        ax.scatter(anos, valores, s=30, color=cor, zorder=4,
                   edgecolor="white", linewidth=1.4)
        ax.annotate(" %s (%s%%)" % (nome, virgula("%.1f" % valores[-1])),
                    (anos[-1], valores[-1]), textcoords="offset points",
                    xytext=(6, 0), va="center", fontsize=9, color=TINTA2)
        ax.annotate(virgula("%.1f" % valores[0]), (anos[0], valores[0]),
                    textcoords="offset points", xytext=(-8, 0), ha="right",
                    va="center", fontsize=8.5, color=TINTA2)
    ax.set_xticks(anos)
    ax.set_xlim(2018.6, 2027.6)
    ax.set_ylim(25, 75)
    ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: "%d" % v))
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: "%d%%" % v))
    ax.set_ylabel("Participação no valor real transferido no Estado",
                  fontsize=9.5, color=TINTA2, labelpad=8)
    fig.tight_layout()
    saida = os.path.join(DEST_BF, "12_concentracao_serie.png")
    fig.savefig(saida, facecolor="white", bbox_inches="tight")
    plt.close(fig)
    return saida


def grafico_participacao_pei(pei):
    """Gasto específico do PEI como fração do total empenhado pela SEDUC."""
    anos = pei["Ano"].astype(int).tolist()
    part = (100 * pei["NUCLEO"] / pei["SEDUC total"]).tolist()
    fig, ax = plt.subplots(figsize=(8.6, 4.6), dpi=300)
    fig.patch.set_facecolor("white")
    eixos_limpos(ax)
    barras = ax.bar(anos, part, width=0.62, color=AZUL, zorder=3)
    for b in barras:
        b.set_edgecolor("white"); b.set_linewidth(1.4)
    for x, v in zip(anos, part):
        ax.annotate(virgula("%.2f%%" % v), (x, v), textcoords="offset points",
                    xytext=(0, 5), ha="center", fontsize=9, color=TINTA2)
    ax.axvline(2023.5, color=EIXO, linewidth=1, linestyle=(0, (4, 3)), zorder=2)
    ax.annotate("LC nº 1.214/2023\n(institucionalização e ampliação)",
                xy=(2023.5, max(part) * 1.02), xytext=(6, 0),
                textcoords="offset points", ha="left", va="top",
                fontsize=8, color=MUTED)
    ax.set_xticks(anos)
    ax.set_ylim(0, max(part) * 1.25)
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: virgula("%.1f%%" % v)))
    ax.set_ylabel("Gasto específico do PEI /\ntotal empenhado pela SEDUC",
                  fontsize=9.5, color=TINTA2, labelpad=8)
    fig.tight_layout()
    saida = os.path.join(DEST_PEI, "participacao_pei_seduc.png")
    fig.savefig(saida, facecolor="white", bbox_inches="tight")
    plt.close(fig)
    return saida


def main():
    sintese = pd.read_csv(os.path.join(DADOS, "bf_tabela_sintese_anual.csv"),
                          sep=";", decimal=",")
    conc = pd.read_csv(os.path.join(DADOS, "bf_tabela_concentracao.csv"),
                       sep=";", decimal=",")
    pei = pd.read_csv(os.path.join(DADOS, "serie_pei_real_dez2025.csv"),
                      sep=";", decimal=",")
    for caminho in (grafico_volume_familias(sintese),
                    grafico_concentracao_serie(conc),
                    grafico_participacao_pei(pei)):
        print("  ->", os.path.relpath(caminho, PROJ))


if __name__ == "__main__":
    main()
