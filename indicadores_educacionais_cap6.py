# -*- coding: utf-8 -*-
"""IDEB e SAERO das escolas de educação integral (Cap. 6, 6.4.2).

Fonte: resposta da Gerência de Educação Integral da SEDUC/RO ao pedido de acesso
à informação, de 11/09/2026, em `Dados pesquisa/dados_educao_integral_seduc/`.

Três armadilhas do dado bruto, tratadas aqui:

1. No IDEB, o valor 0 NÃO é nota: é ausência de divulgação. Em 2021 o índice não
   foi calculado para 7 das 13 escolas. Somar os zeros derrubaria a média.
2. Em "Avaliados(%)" do SAERO as unidades vêm misturadas (0,93 e 85 no mesmo
   campo). Normaliza-se dividindo por 100 o que for maior que 1.
3. A lista de escolas do IDEB é histórica, não atual: inclui Marechal Rondon
   (Vilhena), que saiu do programa, e não inclui Lydia Johnson de Macedo (Porto
   Velho), que entrou depois. As médias comparáveis usam apenas as escolas com
   observação em todos os anos confrontados.

Conferência externa: o IDEB 2023 de 5,8 da EEEMTI Professor Alejandro Yague Mayor
(Ji-Paraná), o maior da série, confere com o divulgado publicamente para a escola.

Uso:  python indicadores_educacionais_cap6.py
"""
import os
import re
import unicodedata

import matplotlib
import numpy as np
import pandas as pd

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

from graficos_bf_cap6 import AZUL, LARANJA, TINTA2, MUTED, EIXO, eixos_limpos, virgula

PROJ = os.path.dirname(os.path.abspath(__file__))
FONTE = os.path.join(PROJ, "Dados pesquisa", "dados_educao_integral_seduc",
                     "PENT-GRÁFICOS IDEB (2017-2023) E SAERO (2023-2024-2025)).xlsx")
FONTE_EF = os.path.join(PROJ, "Dados pesquisa", "dados_educao_integral_seduc",
                        "SAERO 2025 PEI.xlsx")
DEST = os.path.join(PROJ, "Dados pesquisa", "graficos_pei")


def norm(s):
    s = "".join(c for c in unicodedata.normalize("NFKD", str(s)) if not unicodedata.combining(c))
    s = re.sub(r"\s+", " ", s).strip().upper()
    for p in ("EEEMTI ", "EEMTI "):
        s = s.replace(p, "")
    return s.replace("PROFESSOR ", "").replace("-", " ")


def ideb():
    d = pd.read_excel(FONTE, sheet_name="Base da Dados IDEB", header=None)
    t = d.iloc[4:, [1, 3, 6, 7, 8, 9]].copy()
    t.columns = ["municipio", "escola", "2017", "2019", "2021", "2023"]
    t["municipio"] = t["municipio"].ffill()
    for c in ("2017", "2019", "2021", "2023"):
        # 0 = índice não divulgado, não nota zero
        t[c] = pd.to_numeric(t[c], errors="coerce").replace(0, np.nan)
    t["chave"] = t["escola"].map(norm)
    return t.reset_index(drop=True)


def saero(aba):
    d = pd.read_excel(FONTE, sheet_name=aba, header=None).iloc[2:, [1, 2, 3, 4, 5, 6, 7, 8, 9]]
    d.columns = ["municipio", "escola", "ano", "avaliados", "proficiencia",
                 "abaixo", "basico", "proficiente", "avancado"]
    d["municipio"] = d["municipio"].ffill()
    d["escola"] = d["escola"].ffill()
    for c in ("ano", "avaliados", "proficiencia", "abaixo", "basico", "proficiente", "avancado"):
        d[c] = pd.to_numeric(d[c], errors="coerce")
    d = d.dropna(subset=["ano", "proficiencia"])
    d["ano"] = d["ano"].astype(int)
    d["avaliados"] = d["avaliados"].where(d["avaliados"] <= 1, d["avaliados"] / 100)
    d["chave"] = d["escola"].map(norm)
    return d.reset_index(drop=True)


def saero_9ano():
    """SAERO 2025 do 9o ano: o lado do Programa de Educacao Integral."""
    d = pd.read_excel(FONTE_EF, sheet_name="SAERO 2025 PEI", header=None).iloc[2:]
    d.columns = ["regional", "municipio", "escola", "etapa", "disciplina", "previsto",
                 "efetivo", "participacao", "proficiencia", "padrao", "abaixo", "basico",
                 "proficiente", "avancado", "n_ab", "n_ba", "n_pr", "n_av", "acertos"]
    for c in ("previsto", "efetivo", "proficiencia", "abaixo", "basico", "proficiente", "avancado"):
        d[c] = pd.to_numeric(d[c], errors="coerce")
    return d[d["proficiencia"].notna()].reset_index(drop=True)


def referencia_estadual():
    """Proficiencia do Estado no 9o ano, por area, na aba de graficos."""
    d = pd.read_excel(FONTE_EF, sheet_name="BASE DE DADOS GRÁFICOS", header=None)
    out = {}
    for area, linha in (("Língua Portuguesa", 2), ("Matemática", 28)):
        out[area] = float(d.iloc[linha, 1])
    return out


def base_comparavel(d, anos):
    """Escolas com observação em todos os anos pedidos."""
    ok = set.intersection(*[set(d.loc[d.ano == a, "chave"]) for a in anos])
    return d[d.chave.isin(ok)], sorted(ok)


def grafico(lp, mt):
    fig, ax = plt.subplots(figsize=(8.6, 4.8), dpi=300)
    fig.patch.set_facecolor("white")
    eixos_limpos(ax)
    for nome, cor, d in (("Língua Portuguesa", AZUL, lp), ("Matemática", LARANJA, mt)):
        dd, _ = base_comparavel(d, (2023, 2024, 2025))
        g = dd.groupby("ano")["proficiencia"].mean()
        ax.plot(g.index, g.values, color=cor, linewidth=2, zorder=3)
        ax.scatter(g.index, g.values, s=34, color=cor, zorder=4,
                   edgecolor="white", linewidth=1.4)
        for a, v in g.items():
            ax.annotate(virgula("%.1f" % v), (a, v), textcoords="offset points",
                        xytext=(0, 9), ha="center", fontsize=9, color=TINTA2)
        ax.annotate(" " + nome, (g.index[-1], g.values[-1]), textcoords="offset points",
                    xytext=(8, 0), va="center", fontsize=9.5, color=TINTA2)
    ax.set_xticks([2023, 2024, 2025])
    ax.set_xlim(2022.8, 2025.9)
    ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: "%d" % v))
    ax.set_ylabel("Proficiência média (escala SAEB)", fontsize=9.5, color=TINTA2, labelpad=8)
    ax.margins(y=0.22)
    fig.tight_layout()
    saida = os.path.join(DEST, "saero_proficiencia_2023_2025.png")
    fig.savefig(saida, facecolor="white", bbox_inches="tight")
    plt.close(fig)
    return saida


def main():
    d = ideb()
    print("=== IDEB do Ensino Médio, escolas do Programa Escola do Novo Tempo ===")
    print(d[["municipio", "escola", "2017", "2019", "2021", "2023"]].to_string(index=False))
    print("\nobservações válidas:", {c: int(d[c].notna().sum()) for c in ("2017", "2019", "2021", "2023")})
    comp = d[d[["2017", "2019", "2023"]].notna().all(axis=1)]
    print("base comparável 2017/2019/2023: %d escolas | %s" % (
        len(comp), " ".join("%s: %.2f" % (c, comp[c].mean()) for c in ("2017", "2019", "2023"))))
    print("  caem de 2019 para 2023: %d de %d" % (int((comp["2023"] < comp["2019"]).sum()), len(comp)))

    lp, mt = saero("SAERO _ LP"), saero("SAERO - MAT")
    print("\n=== SAERO: proficiência média e abaixo do básico (base comparável) ===")
    for nome, dd in (("Língua Portuguesa", lp), ("Matemática", mt)):
        b, escolas = base_comparavel(dd, (2023, 2024, 2025))
        g = b.groupby("ano").agg(prof=("proficiencia", "mean"), abaixo=("abaixo", "mean"))
        print(" %-18s (%d escolas)" % (nome, len(escolas)))
        for a, r in g.iterrows():
            print("    %d: proficiência %.1f | abaixo do básico %.1f%%" % (a, r["prof"], 100 * r["abaixo"]))
    ef = saero_9ano()
    est = referencia_estadual()
    print("")
    print("=== SAERO 2025, 9o ano (escolas do Programa de Educacao Integral) ===")
    print("  %d escolas | %d previstos | %d avaliados" % (
        ef["escola"].nunique(), ef["previsto"].sum() // 2, ef["efetivo"].sum() // 2))
    for area, g in ef.groupby("disciplina"):
        ref = est[area]
        print("  %-18s proficiencia %.1f (Estado: %.0f) | acima do Estado: %d de %d | abaixo do basico %.1f%%"
              % (area, g["proficiencia"].mean(), ref,
                 int((g["proficiencia"] > ref).sum()), len(g), g["abaixo"].mean()))
        print("     padrao:", dict(g["padrao"].value_counts()))

    print("\n  ->", os.path.relpath(grafico(lp, mt), PROJ))


if __name__ == "__main__":
    main()
