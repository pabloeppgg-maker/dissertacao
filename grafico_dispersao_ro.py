"""
Gráfico de dispersão + regressão + teste de significância
Educação em tempo integral (Censo 2025) x Cobertura do Bolsa Família (2025)
Nível: município - Rondônia (52 municípios)

Saídas:
  dispersao_integral_bf_ro.png  (300 dpi, para a dissertação)
  resultado_correlacao.txt      (r, p-valor, equação da reta)

Dependências: pandas, numpy, scipy, matplotlib
"""
import numpy as np
import pandas as pd
from scipy import stats
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter

PASTA = r"C:\Users\01271726297\Desktop\dissertação"
BASE  = fr"{PASTA}\base_analise_ro_2025.parquet"
PNG   = fr"{PASTA}\dispersao_integral_bf_ro.png"
TXT   = fr"{PASTA}\resultado_correlacao.txt"

# Eixos: X = cobertura do BF (famílias por 1.000 hab.), Y = % tempo integral (básica)
XCOL, YCOL = "BF_COB_POR_1000HAB", "PCT_INTEGRAL_BAS"
ACCENT, INK, MUTED, GRID = "#2166AC", "#222222", "#666666", "#DDDDDD"


def main():
    df = pd.read_parquet(BASE).dropna(subset=[XCOL, YCOL]).copy()
    x = df[XCOL].to_numpy(float)
    y = df[YCOL].to_numpy(float)
    n = len(df)

    # --- estatística -------------------------------------------------------
    r_p, p_p = stats.pearsonr(x, y)      # Pearson
    r_s, p_s = stats.spearmanr(x, y)     # Spearman
    slope, intercept, r_val, p_val, se = stats.linregress(x, y)
    r2 = r_val ** 2

    # --- figura ------------------------------------------------------------
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10})
    fig, ax = plt.subplots(figsize=(8.5, 6), dpi=300)

    ax.scatter(x, y, s=45, color=ACCENT, alpha=0.75,
               edgecolor="white", linewidth=0.7, zorder=3)

    # reta de regressão + faixa de confiança visual (95%)
    xs = np.linspace(x.min(), x.max(), 100)
    ys = slope * xs + intercept
    ax.plot(xs, ys, color=INK, linewidth=1.8, zorder=4,
            label=f"Reta: y = {slope:.3f}x + {intercept:.2f}")

    # rótulos SELETIVOS com deslocamento manual (evita poluir e encavalar os 52)
    # cada entrada: (dx, dy em pontos, alinhamento horizontal)
    destaque = {
        "Colorado do Oeste":       (8, 2, "left"),
        "Seringueiras":            (8, 2, "left"),
        "Novo Horizonte do Oeste": (8, 2, "left"),
        "Porto Velho":             (0, 8, "center"),
        "Candeias do Jamari":      (-8, 4, "right"),
        "Costa Marques":           (-8, -12, "right"),
        "Vale do Anari":           (-8, 8, "right"),
        "Pimenteiras do Oeste":    (0, -14, "center"),
        "Machadinho D'Oeste":      (0, 8, "center"),
    }
    for _, row in df.iterrows():
        nome = row["NO_MUNICIPIO"]
        if nome in destaque:
            dx, dy, ha = destaque[nome]
            ax.annotate(nome, (row[XCOL], row[YCOL]),
                        xytext=(dx, dy), textcoords="offset points",
                        fontsize=7.5, color=MUTED, ha=ha)

    # --- caixa de estatística ---------------------------------------------
    def estrelas(p):
        return "***" if p < .001 else "**" if p < .01 else "*" if p < .05 else "n.s."
    txt = (f"n = {n} municípios\n"
           f"Pearson  r = {r_p:.3f}  (p = {p_p:.3f}) {estrelas(p_p)}\n"
           f"Spearman ρ = {r_s:.3f}  (p = {p_s:.3f}) {estrelas(p_s)}\n"
           f"R² = {r2:.3f}")
    ax.text(0.97, 0.97, txt, transform=ax.transAxes, ha="right", va="top",
            fontsize=8.5, color=INK, family="monospace",
            bbox=dict(boxstyle="round,pad=0.5", facecolor="white",
                      edgecolor=GRID))

    # --- eixos / estética ABNT --------------------------------------------
    ax.set_xlabel("Cobertura do Bolsa Família — famílias por 1.000 habitantes (média 2025)",
                  fontsize=9.5, color=INK)
    ax.set_ylabel("Matrículas em tempo integral — % da educação básica (Censo 2025)",
                  fontsize=9.5, color=INK)
    ax.set_title("Educação em tempo integral × Bolsa Família nos municípios de Rondônia",
                 fontsize=11.5, color=INK, pad=12)
    ax.yaxis.set_major_formatter(PercentFormatter(decimals=0))
    ax.grid(True, color=GRID, linewidth=0.7, zorder=0)
    for s in ["top", "right"]:
        ax.spines[s].set_visible(False)
    for s in ["left", "bottom"]:
        ax.spines[s].set_color(MUTED)
    ax.tick_params(colors=MUTED)
    ax.legend(loc="lower left", fontsize=8, frameon=False)

    fig.tight_layout()
    fig.savefig(PNG, bbox_inches="tight")
    print(f"[OK] figura salva: {PNG}")

    # --- relatório texto ---------------------------------------------------
    rel = (
        "CORRELAÇÃO: % tempo integral (básica) x cobertura Bolsa Família por 1.000 hab.\n"
        f"n = {n} municípios de Rondônia (2025)\n\n"
        f"Pearson:  r = {r_p:.4f} | p = {p_p:.4f} | {estrelas(p_p)}\n"
        f"Spearman: rho = {r_s:.4f} | p = {p_s:.4f} | {estrelas(p_s)}\n"
        f"Regressão: y = {slope:.4f}x + {intercept:.4f} | R2 = {r2:.4f} | "
        f"erro padrão(slope) = {se:.4f}\n\n"
        "Legenda: *** p<0,001 | ** p<0,01 | * p<0,05 | n.s. não significativo\n"
        "Obs.: análise ecológica (município); correlação não é causalidade.\n"
    )
    with open(TXT, "w", encoding="utf-8") as f:
        f.write(rel)
    print("\n" + rel)


if __name__ == "__main__":
    main()
