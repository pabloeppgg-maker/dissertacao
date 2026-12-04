# -*- coding: utf-8 -*-
"""Documenta e recalcula a validação do classificador do gasto da educação integral
(Tabela 7 e parágrafo de método de 6.2.2), a partir da amostra JÁ JULGADA.

Entrada: Dados pesquisa/amostra_julgada_pei.csv (260 históricos distintos; sorteio de
validacao_amostra_pei.py com semente 20260810; julgamento por um único julgador, o autor).

Rótulos (coluna j): ESP gasto específico do programa; ESC repasse ordinário a escola do
programa; NAO não é gasto do programa; DUV indeterminado pelo histórico.

Estimador (o mesmo de validacao_calculo_pei.py): razão ponderada pelo valor dentro de cada
estrato, expandida ao valor total do estrato (V_estrato / valor amostrado). Intervalo de 95%
por bootstrap estratificado (4.000 reamostragens, semente 11).

Revisão de 04/12/2026: o id 187 (mobiliário para o NEJA e a Subgerência de Educação
Integral, R$ 4,43 mi, nota 2021NE008501) foi julgado ESP em 10/08, mas a própria regra
(regra_pei.NE_REDE_GERAL) passou a excluí-lo como aquisição para a rede inteira. Aqui ele
conta como NAO, por coerência com o critério. Sem essa revisão, um único histórico,
multiplicado pelo peso do estrato (11,7), responderia por R$ 52 mi de falso negativo.
"""
import os
import numpy as np
import pandas as pd

D = os.path.dirname(os.path.abspath(__file__))
am = pd.read_csv(os.path.join(D, "Dados pesquisa", "amostra_julgada_pei.csv"),
                 sep=";", decimal=",", encoding="utf-8-sig")
am.loc[am.id == 187, "j"] = "NAO"

P = ["P_alto", "P_med", "P_baixo"]
N = ["N_susp", "N_resto"]
rng = np.random.default_rng(11)


def massa(df, estratos, crit):
    """valor expandido dos históricos com rótulo em crit."""
    t = 0.0
    for e in estratos:
        s = df[df.estrato == e]
        t += s.loc[s.j.isin(crit), "valor"].sum() * s.V_estrato.iloc[0] / s.valor.sum()
    return t


TOT_P = am[am.estrato.isin(P)].groupby("estrato").V_estrato.first().sum()


def estimar(crit, boot=4000):
    vp, fn = massa(am, P, crit), massa(am, N, crit)
    bp, br = [], []
    for _ in range(boot):
        r = pd.concat([am[am.estrato == e].sample(frac=1, replace=True,
                                                  random_state=int(rng.integers(1e9)))
                       for e in P + N])
        # reamostra mantém V_estrato; o peso usa o valor amostrado na réplica
        v, f = massa(r, P, crit), massa(r, N, crit)
        bp.append(v / TOT_P)
        br.append(f / (v + f) if v + f else np.nan)
    return vp / TOT_P, fn / (vp + fn), np.percentile(bp, [2.5, 97.5]), np.nanpercentile(br, [2.5, 97.5]), vp, fn


print("TABELA 7 — contagens e valores (R$ nominais)")
t = am.groupby("estrato").agg(N=("N_estrato", "first"), V=("V_estrato", "first"),
                              n=("id", "size"), v=("valor", "sum"),
                              vmin=("valor", "min"), vmax=("valor", "max"))
t["peso"] = t.V / t.v
print(t.reindex(P + N).to_string(float_format=lambda x: f"{x:,.2f}"))
print(pd.crosstab(am.estrato, am.j).reindex(P + N).to_string())
print(am.pivot_table(index="estrato", columns="j", values="valor", aggfunc="sum", fill_value=0)
        .reindex(P + N).to_string(float_format=lambda x: f"{x:,.0f}"))
# Cortes recalculados em 04/12/2026 com a lógica de validacao_amostra_pei.py (dicionário da
# época): mediana e percentil 90 do valor por histórico entre os 1.180 classificados. Os
# estratos saíram com 118, 472, 590, 571 e 42.794 históricos, iguais aos do sorteio.
print("\ncortes entre os estratos P: R$ 25.803,77 (mediana) e R$ 323.083,84 (percentil 90)")
print(f"valor classificado como programa (estratos P): R$ {TOT_P:,.2f}")

for nome, crit in [("ESTRITA (ESP)", {"ESP"}),
                   ("AMPLA (ESP+ESC), duvidosos como erro", {"ESP", "ESC"}),
                   ("AMPLA, duvidosos como acerto", {"ESP", "ESC", "DUV"})]:
    p, f, ip, if_, vp, fn = estimar(crit)
    print(f"\n{nome}: precisão {p*100:.1f}% [{ip[0]*100:.1f}–{ip[1]*100:.1f}]  "
          f"furo {f*100:.1f}% [{if_[0]*100:.1f}–{if_[1]*100:.1f}]  vp R$ {vp:,.0f}  fn R$ {fn:,.0f}")

# ---- separação gasto específico × repasse ordinário (base da Tabela 5)
import sys
sys.path.insert(0, D)
import regra_pei as R
s = am[am.estrato.isin(P) & am.j.isin(["ESP", "ESC"])].copy()
s["regra"] = np.where(s.H.str.contains(R.REPASSE_ORDINARIO, regex=True), "ESC", "ESP")
s["w"] = s.valor * s.V_estrato / am[am.estrato.isin(P)].groupby("estrato").valor.transform("sum").reindex(s.index)
ok = s.regra == s.j
print(f"\nconcordância regra × julgamento na separação ESP/ESC: {ok.sum()} de {len(s)} históricos;"
      f" {s[ok].w.sum()/s.w.sum()*100:.1f}% do valor expandido")
