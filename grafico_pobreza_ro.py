"""
As duas políticas medidas contra a mesma base de carência (item C1 da banca).

Eixo X comum: famílias em situação de pobreza (inclusive extrema pobreza)
registradas no CadÚnico por 1.000 habitantes, dez/2025 (API MI Social/SAGI-MDS,
coletada por cadunico_pobreza_ro.py; população do Censo 2022).
  (a) Y = cobertura da transferência de renda (famílias por 1.000 hab., média 2025)
  (b) Y = matrículas em tempo integral (% da educação básica, Censo Escolar 2025)

Sem reta ajustada, como no gráfico de dispersão anterior: o coeficiente vai na
caixa, a leitura é de tendência e não de modelo.

Saídas:
  dispersao_pobreza_politicas_ro.png
  resultado_correlacao_pobreza.txt
"""
import os

import pandas as pd
from scipy import stats
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter

PASTA = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.join(PASTA, "base_analise_ro_2025.parquet")
CAD = os.path.join(PASTA, "Dados pesquisa", "cadunico_pobreza_ro.csv")
PNG = os.path.join(PASTA, "dispersao_pobreza_politicas_ro.png")
TXT = os.path.join(PASTA, "resultado_correlacao_pobreza.txt")

ACCENT, INK, MUTED, GRID = "#2166AC", "#222222", "#666666", "#DDDDDD"


def carregar():
    base = pd.read_parquet(BASE)
    base["cod6"] = base["COD_IBGE_MUN"].astype(str).str[:6].astype(int)
    cad = pd.read_csv(CAD, sep=";")
    cad = cad[cad.ano == 2025].set_index("cod_ibge6")
    df = base.set_index("cod6").join(cad, how="inner")
    if len(df) != 52:
        raise SystemExit("esperados 52 municípios, vieram %d" % len(df))
    df["POB_POR_1000HAB"] = 1000 * (df.fam_extrema_pobreza + df.fam_pobreza) / df.POP_2022
    return df


def estrelas(p):
    return "***" if p < .001 else "**" if p < .01 else "*" if p < .05 else "n.s."


def num(v, casas):
    return ("%.*f" % (casas, v)).replace(".", ",")


def pval(p):
    return "p < 0,001" if p < .001 else "p = " + num(p, 3)


def caixa(ax, x, y, canto):
    r, p = stats.pearsonr(x, y)
    s, ps = stats.spearmanr(x, y)
    txt = (f"Pearson  r = {num(r, 2)} ({pval(p)}) {estrelas(p)}\n"
           f"Spearman ρ = {num(s, 2)} ({pval(ps)}) {estrelas(ps)}")
    # canto livre de pontos: "sup" (superior direito) ou "inf" (inferior direito)
    yy, va = (0.97, "top") if canto == "sup" else (0.03, "bottom")
    ax.text(0.97, yy, txt, transform=ax.transAxes, ha="right", va=va,
            fontsize=7.5, color=INK, family="monospace",
            bbox=dict(boxstyle="round,pad=0.4", facecolor="white", edgecolor=GRID))
    return r, p, s, ps


def estilo(ax):
    ax.grid(True, color=GRID, linewidth=0.7, zorder=0)
    for s in ["top", "right"]:
        ax.spines[s].set_visible(False)
    for s in ["left", "bottom"]:
        ax.spines[s].set_color(MUTED)
    ax.tick_params(colors=MUTED, labelsize=8)


def main():
    df = carregar()
    x = df["POB_POR_1000HAB"]
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9})
    fig, (a, b) = plt.subplots(1, 2, figsize=(10, 4.6), dpi=300)

    paineis = [
        (a, df["BF_COB_POR_1000HAB"], "(a) Transferência de renda federal",
         "Famílias beneficiárias por 1.000 hab. (média 2025)", False, "inf"),
        (b, df["PCT_INTEGRAL_BAS"], "(b) Educação em tempo integral",
         "Matrículas em tempo integral, % da educação básica (2025)", True, "sup"),
    ]
    linhas = []
    for ax, y, titulo, ylab, pct, canto in paineis:
        ax.scatter(x, y, s=28, color=ACCENT, alpha=0.75,
                   edgecolor="white", linewidth=0.6, zorder=3)
        r, p, s, ps = caixa(ax, x, y, canto)
        linhas.append(f"{titulo}: r = {r:.4f} (p = {p:.4f}); rho = {s:.4f} (p = {ps:.4f})")
        ax.set_title(titulo, fontsize=9.5, color=INK, loc="left")
        ax.set_ylabel(ylab, fontsize=8, color=INK)
        ax.set_xlabel("Famílias em pobreza no CadÚnico por 1.000 hab. (dez. 2025)",
                      fontsize=8, color=INK)
        if pct:
            ax.yaxis.set_major_formatter(PercentFormatter(decimals=0))
        estilo(ax)

    fig.tight_layout(w_pad=3)
    fig.savefig(PNG, bbox_inches="tight", facecolor="white")
    print("[OK]", PNG)

    extra = []
    for col in ("PCT_INTEGRAL_MED", "PCT_INTEGRAL_FUND"):
        r, p = stats.pearsonr(x, df[col])
        extra.append(f"pobreza x {col}: r = {r:.4f} (p = {p:.4f})")
    rel = ("Pobreza registrada no CadÚnico (pobreza + extrema pobreza, dez/2025) por 1.000 hab.\n"
           f"n = {len(df)} municípios de Rondônia\n\n" + "\n".join(linhas + extra) +
           "\n\nAnálise ecológica (município); correlação não é causalidade.\n")
    with open(TXT, "w", encoding="utf-8") as f:
        f.write(rel)
    print(rel)


if __name__ == "__main__":
    main()
