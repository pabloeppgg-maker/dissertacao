# -*- coding: utf-8 -*-
"""Gráficos do Bolsa Família para o Cap. 6, em R$ de dezembro de 2025.

Lê `Dados pesquisa/serie_bf_real_dez2025.csv` e as tabelas derivadas, produzidas
por serie_bf_deflacionada.py.

Gráfico A — cobertura e valor médio, 2019-2025, em DOIS PAINÉIS.
  São duas medidas de escalas incomparáveis (milhares de famílias x reais por
  família). Num eixo duplo a inclinação relativa das duas curvas seria um artefato
  da escolha das escalas; em painéis empilhados com o mesmo eixo de tempo, o
  descolamento entre cobertura e valor aparece sem esse artifício.

Gráfico B — concentração territorial: os 10 maiores municípios, 2019 x 2025.
  Barras horizontais agrupadas, ordenadas pela participação de 2025.

Paleta: slots categóricos 1 e 2 do sistema já usado nos Gráficos 1 e 3
(#2a78d6 / #eb6834), validados com validate_palette.js contra fundo claro
(ALL CHECKS PASS; ΔE 24,7 protan, 33,6 visão normal).

Uso:  python graficos_bf_cap6.py
"""
import os

import matplotlib
import pandas as pd

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

PROJ = os.path.dirname(os.path.abspath(__file__))
DADOS = os.path.join(PROJ, "Dados pesquisa")
DEST = os.path.join(DADOS, "graficos_bf")
os.makedirs(DEST, exist_ok=True)

AZUL, LARANJA, VERDE = "#2a78d6", "#eb6834", "#1baf7a"
TINTA, TINTA2, MUTED = "#0b0b0b", "#52514e", "#898781"
GRID, EIXO = "#e1e0d9", "#c3c2b7"

plt.rcParams["font.family"] = ["Arial", "DejaVu Sans"]

# Anos em que o Auxílio Emergencial substituiu na prática a transferência
# regular: o dado do painel existe, mas subestima o que a família recebeu.
LACUNA = (2020, 2021)


def virgula(s):
    """Separador decimal em portugues nos rotulos."""
    return s.replace(".", ",")


MINUSCULAS = {"do", "da", "de", "dos", "das", "e"}


def nome_proprio(nome):
    """'CANDEIAS DO JAMARI' -> 'Candeias do Jamari' (conectivos em minuscula)."""
    partes = nome.title().split()
    return " ".join(p if i == 0 or p.lower() not in MINUSCULAS else p.lower()
                    for i, p in enumerate(partes))


def eixos_limpos(ax):
    ax.set_facecolor("white")
    ax.grid(axis="y", color=GRID, linewidth=0.8, zorder=0)
    ax.set_axisbelow(True)
    for lado in ("top", "right"):
        ax.spines[lado].set_visible(False)
    for lado in ("left", "bottom"):
        ax.spines[lado].set_color(EIXO)
    ax.tick_params(colors=TINTA2, labelsize=9, length=0)


def grafico_a(sintese):
    """Decomposicao do crescimento: total = cobertura x valor por familia.

    Tudo indexado a 2019 = 100, o que poe as tres series no MESMO eixo (um
    eixo duplo tornaria a inclinacao relativa um artefato das escalas) e deixa
    ver o que o Grafico 1, em reais e mensal, nao mostra: o gasto cresce muito
    mais pelo valor unitario do que pela cobertura.
    """
    anos = sintese["ano"].tolist()
    base = sintese[sintese.ano == 2019].iloc[0]
    series = [
        ("Valor real total", AZUL,
         (100 * sintese["valor_real_ano"] / base["valor_real_ano"]).tolist()),
        ("Valor médio por família", LARANJA,
         (100 * sintese["valor_medio_real"] / base["valor_medio_real"]).tolist()),
        ("Famílias atendidas", VERDE,
         (100 * sintese["familias_media_mes"] / base["familias_media_mes"]).tolist()),
    ]

    fig, ax = plt.subplots(figsize=(8.6, 5.0), dpi=300)
    fig.patch.set_facecolor("white")
    eixos_limpos(ax)

    ax.axhline(100, color=EIXO, linewidth=1, zorder=2)
    ax.axvspan(LACUNA[0] - 0.5, LACUNA[1] + 0.5, color=MUTED, alpha=0.10, zorder=1)

    for nome, cor, valores in series:
        ax.plot(anos, valores, color=cor, linewidth=2, zorder=3, label=nome)
        ax.scatter(anos, valores, s=30, color=cor, zorder=4,
                   edgecolor="white", linewidth=1.4)
        # Rotulo direto no fim de cada linha: alem de dispensar a busca na
        # legenda, e' o "relief" que o validador exige para o verde, cujo
        # contraste contra o fundo claro fica abaixo de 3:1.
        # O rotulo traz a leitura do indice ja feita ("5,3 vezes o de 2019"):
        # o numero do indice entre parenteses confundia a banca (23/09/2026).
        vezes = valores[-1] / 100
        ax.annotate(" %s:\n %s %s o de 2019" % (nome, virgula("%.1f" % vezes),
                                                 "vez" if vezes < 2 else "vezes"),
                    (anos[-1], valores[-1]), textcoords="offset points",
                    xytext=(6, 0), va="center", fontsize=9, color=TINTA2)

    ax.annotate("Auxílio Emergencial:\ndado subestima a transferência",
                xy=(2020.5, 560), ha="center", va="center",
                fontsize=8, color=MUTED)

    ax.set_xticks(anos)
    ax.set_xlim(2018.85, 2026.9)
    ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: "%d" % v))
    ax.annotate("nível de 2019 = 100", xy=(2025.2, 100), xytext=(0, -9),
                textcoords="offset points", ha="left", va="center",
                fontsize=8, color=MUTED)
    ax.set_ylabel("Índice (2019 = 100)", fontsize=9.5, color=TINTA2, labelpad=8)
    fig.tight_layout()
    saida = os.path.join(DEST, "09_indice_cobertura_e_valor.png")
    fig.savefig(saida, facecolor="white", bbox_inches="tight")
    plt.close(fig)
    return saida


def grafico_b(municipios):
    a, b = 2019, 2025
    top = (municipios[municipios.ano == b]
           .sort_values("participacao", ascending=False).head(10))
    nomes = [nome_proprio(n) for n in top["municipio"].tolist()]
    p_b = top["participacao"].tolist()
    ref = municipios[municipios.ano == a].set_index("municipio")["participacao"]
    ref.index = [nome_proprio(n) for n in ref.index]
    p_a = [float(ref.get(n, 0)) for n in nomes]

    y = range(len(nomes))
    alt = 0.38
    fig, ax = plt.subplots(figsize=(8.6, 5.4), dpi=300)
    fig.patch.set_facecolor("white")
    ax.set_facecolor("white")
    ax.grid(axis="x", color=GRID, linewidth=0.8, zorder=0)
    ax.set_axisbelow(True)
    for lado in ("top", "right", "left"):
        ax.spines[lado].set_visible(False)
    ax.spines["bottom"].set_color(EIXO)
    ax.tick_params(colors=TINTA2, labelsize=9, length=0)

    ax.barh([v + alt / 2 for v in y], p_a, height=alt, color=AZUL, zorder=3,
            label="2019", edgecolor="white", linewidth=1.4)
    ax.barh([v - alt / 2 for v in y], p_b, height=alt, color=LARANJA, zorder=3,
            label="2025", edgecolor="white", linewidth=1.4)

    for v, (va, vb) in enumerate(zip(p_a, p_b)):
        ax.annotate(virgula("%.1f%%" % va), (va, v + alt / 2), xytext=(4, 0),
                    textcoords="offset points", va="center", fontsize=8.5, color=TINTA2)
        ax.annotate(virgula("%.1f%%" % vb), (vb, v - alt / 2), xytext=(4, 0),
                    textcoords="offset points", va="center", fontsize=8.5, color=TINTA2)

    ax.set_yticks(list(y))
    ax.set_yticklabels(nomes, fontsize=9, color=TINTA)
    ax.invert_yaxis()
    ax.set_xlabel("Participação no valor real transferido no Estado (%)",
                  fontsize=9.5, color=TINTA2, labelpad=8)
    ax.margins(x=0.12)
    leg = ax.legend(frameon=False, fontsize=9, loc="lower right", ncols=2)
    for t in leg.get_texts():
        t.set_color(TINTA2)
    fig.tight_layout()
    saida = os.path.join(DEST, "10_concentracao_municipios.png")
    fig.savefig(saida, facecolor="white", bbox_inches="tight")
    plt.close(fig)
    return saida


def main():
    sintese = pd.read_csv(os.path.join(DADOS, "bf_tabela_sintese_anual.csv"),
                          sep=";", decimal=",")
    municipios = pd.read_csv(os.path.join(DADOS, "bf_tabela_municipios.csv"),
                             sep=";", decimal=",")
    for caminho in (grafico_a(sintese), grafico_b(municipios)):
        print("  ->", os.path.relpath(caminho, PROJ))


if __name__ == "__main__":
    main()


# ----------------------------------------------------------------- PEI ---
# Mantido aqui por reaproveitar a paleta e os helpers de eixo; o dado vem de
# tabelas_pei_cap6.py.

def grafico_origem_pei():
    """Origem do gasto proprio da educacao integral, empilhado por ano.

    Empilhado, e nao linhas: a mensagem e' a SUBSTITUICAO da fonte dentro de um
    total que encolhe. Tres origens categoricas desde 18/09/2026, quando a LDO 2019
    (Lei 4.337/2018, art. 5, par. 8-9) e a Portaria STN 710/2021 permitiram decidir
    todos os codigos (ver Dados pesquisa/fontes_ro_mapa.csv): Federal (FNDE),
    FUNDEB (reparticao intraestadual de impostos) e Estadual (tesouro). A antiga
    classe cinza "sem detalhamento" deixou de existir.
    """
    d = pd.read_csv(os.path.join(DADOS, "pei_tabela_origem_fonte.csv"),
                    sep=";", decimal=",", index_col=0)
    anos = d.index.astype(int).tolist()
    fed = (d["Federal"] / 1e6).tolist()
    fun = (d["FUNDEB"] / 1e6).tolist()
    est = (d["Estadual"] / 1e6).tolist()

    fig, ax = plt.subplots(figsize=(8.6, 5.0), dpi=300)
    fig.patch.set_facecolor("white")
    eixos_limpos(ax)

    L = 0.62
    b1 = ax.bar(anos, fed, width=L, color=AZUL, zorder=3, label="Federal (FNDE)")
    b2 = ax.bar(anos, fun, width=L, bottom=fed, color=VERDE, zorder=3, label="FUNDEB")
    b3 = ax.bar(anos, est, width=L, bottom=[f + u for f, u in zip(fed, fun)],
                color=LARANJA, zorder=3, label="Estadual (tesouro)")
    for barras in (b1, b2, b3):
        for b in barras:
            b.set_edgecolor("white"); b.set_linewidth(1.6)

    for x, f, u, e in zip(anos, fed, fun, est):
        total = f + u + e
        ax.annotate(virgula("%.1f" % total), (x, total), textcoords="offset points",
                    xytext=(0, 6), ha="center", fontsize=9, color=TINTA2)

    ax.set_xticks(anos)
    ax.set_ylabel("R$ milhões de dezembro de 2025", fontsize=9.5, color=TINTA2, labelpad=8)
    ax.margins(y=0.16)
    leg = ax.legend(frameon=False, fontsize=9, loc="upper right", ncols=3)
    for t in leg.get_texts():
        t.set_color(TINTA2)
    fig.tight_layout()
    saida = os.path.join(DADOS, "graficos_pei", "origem_fonte_pei.png")
    fig.savefig(saida, facecolor="white", bbox_inches="tight")
    plt.close(fig)
    return saida
