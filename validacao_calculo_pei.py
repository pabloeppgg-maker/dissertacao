# -*- coding: utf-8 -*-
"""Estima precisao e recall do classificador do gasto do PEI a partir da amostra julgada.

Rotulos:
  ESP  gasto especifico do programa (so' existe por causa do PEI: gratificacao PENT,
       formacao no modelo, material/equipamento das escolas do programa)
  ESC  repasse ordinario (PNAE, PEALE, PROAFI, Excelencia) a uma escola que e' EEEMTI —
       a escola receberia esse repasse mesmo se fosse regular
  NAO  nao e' PEI
  DUV  indeterminado pelo historico (texto truncado ou ambiguo)

Duas leituras de 'gasto do PEI' saem daqui: ESTRITA (so' ESP) e AMPLA (ESP + ESC).
Estimativas ponderadas pelo valor, com bootstrap estratificado para o intervalo.
"""
import pandas as pd, numpy as np, os

d = os.path.dirname(os.path.abspath(__file__))
am = pd.read_csv(os.path.join(d, "amostra_validacao.csv"), sep=";", decimal=",", encoding="utf-8-sig")
rng = np.random.default_rng(11)

J = {}
def marca(rotulo, ids):
    for i in ids:
        J[i] = rotulo

marca("ESP", [1,3,4,5,6,8,10,11,12,14,16,17,18,19,21,22,24,26,28,29,30,31,32,33,34,35,36,38,39,40,
               41,42,44,46,47,49,50,51,52,53,55,56,57,58,59,
               61,69,75,95, 117,129,139,144,145,149])
marca("ESC", [7,9,15,45,54,
               62,63,64,65,66,67,68,70,71,72,73,74,76,79,80,81,82,83,84,85,86,87,88,89,90,92,93,94,
               96,97,99,100,101,102,103,104,105,106,107,108,109,110,
               111,112,113,114,116,118,119,120,121,122,123,124,126,127,128,130,131,132,133,134,135,
               136,137,141,142,143,147,148,150])
marca("NAO", [48,60,138])
marca("DUV", [2,13,20,23,25,27,37,43, 77,78,91,98, 115,125,140,146])

# estratos N: tudo NAO, exceto os falsos negativos identificados na leitura
marca("NAO", [i for i in am[am.estrato.isin(["N_susp","N_resto"])].id])
marca("ESP", [181, 187, 208])   # simposio de lideres protagonistas; mobiliario da Subgerencia
marca("ESC", [191])             # PROAFI a EEEFM Bela Vista / integral
marca("DUV", [213])             # "Projeto Guapore de Educacao Integral" — outro programa?

am["j"] = am.id.map(J)
assert am.j.notna().all(), "faltou julgar alguma unidade"

P = ["P_alto", "P_med", "P_baixo"]
N = ["N_susp", "N_resto"]


def expandir(sub):
    """peso de expansao em R$: quanto do estrato cada unidade amostrada representa."""
    return sub.V_estrato.iloc[0] / sub.valor.sum()


def estimar(criterio, boot=4000):
    """criterio: conjunto de rotulos que contam como PEI verdadeiro."""
    # ---- precisao (estratos P) e massa de verdadeiros positivos
    vp = 0.0
    for e in P:
        s = am[am.estrato == e]
        vp += s.loc[s.j.isin(criterio), "valor"].sum() * expandir(s)
    total_pred = am[am.estrato.isin(P)].V_estrato.groupby(am.estrato).first().sum()
    prec = vp / total_pred

    # ---- falsos negativos (estratos N)
    fn = 0.0
    for e in N:
        s = am[am.estrato == e]
        fn += s.loc[s.j.isin(criterio), "valor"].sum() * expandir(s)
    rec = vp / (vp + fn)

    # ---- bootstrap estratificado
    bs_p, bs_r = [], []
    for _ in range(boot):
        vpb = fnb = 0.0
        for e in P:
            s = am[am.estrato == e]
            r = s.sample(len(s), replace=True, random_state=int(rng.integers(1e9)))
            vpb += r.loc[r.j.isin(criterio), "valor"].sum() * (s.V_estrato.iloc[0] / r.valor.sum())
        for e in N:
            s = am[am.estrato == e]
            r = s.sample(len(s), replace=True, random_state=int(rng.integers(1e9)))
            fnb += r.loc[r.j.isin(criterio), "valor"].sum() * (s.V_estrato.iloc[0] / r.valor.sum())
        bs_p.append(vpb / total_pred)
        bs_r.append(vpb / (vpb + fnb) if (vpb + fnb) > 0 else np.nan)
    return prec, rec, vp, fn, np.nanpercentile(bs_p, [2.5, 97.5]), np.nanpercentile(bs_r, [2.5, 97.5])


print("=" * 92)
print("COMPOSICAO DA AMOSTRA (n = 260 historicos distintos)")
print("=" * 92)
print(pd.crosstab(am.estrato, am.j).to_string())
print("\nvalor amostrado por estrato e rotulo (R$):")
print(am.pivot_table(index="estrato", columns="j", values="valor", aggfunc="sum", fill_value=0)
        .apply(lambda c: c.map(lambda v: f"{v:,.0f}")).to_string())

TOT = am[am.estrato.isin(P)].V_estrato.groupby(am.estrato).first().sum()
print(f"\ngasto classificado como PEI (o que se esta validando): R$ {TOT:,.0f}")

for nome, crit in [("ESTRITA  (so' gasto especifico do programa)", {"ESP"}),
                   ("AMPLA    (especifico + repasse ordinario a escola do programa)", {"ESP", "ESC"})]:
    prec, rec, vp, fn, ip, ir = estimar(crit)
    print("\n" + "=" * 92)
    print(f"LEITURA {nome}")
    print("=" * 92)
    print(f"  precisao ....... {prec*100:>6.1f}%   IC95% [{ip[0]*100:.1f}% – {ip[1]*100:.1f}%]")
    print(f"  recall ......... {rec*100:>6.1f}%   IC95% [{ir[0]*100:.1f}% – {ir[1]*100:.1f}%]")
    print(f"  gasto verdadeiro capturado ....... R$ {vp:>14,.0f}")
    print(f"  gasto perdido (falso negativo) ... R$ {fn:>14,.0f}")
    print(f"  ESTIMATIVA CORRIGIDA DO GASTO .... R$ {vp+fn:>14,.0f}")

print("\n\nunidades DUVIDOSAS para o usuario auditar (o historico nao decide):")
for _, r in am[am.j == "DUV"].sort_values("valor", ascending=False).iterrows():
    print(f"  id {r.id:>3} | {r.estrato:<8} | {r.ano} | PA{r.PA} | R$ {r.valor:>11,.0f} | {str(r.H)[:105]}")
am.to_csv(os.path.join(d, "amostra_julgada.csv"), sep=";", decimal=",", index=False, encoding="utf-8-sig")
