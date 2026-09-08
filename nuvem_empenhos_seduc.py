# -*- coding: utf-8 -*-
"""Figura: nuvens de palavras dos historicos de empenho da SEDUC/RO, 2019-2025.

Painel A — corpus completo da execucao orcamentaria da SEDUC.
Painel B — subcorpus do Programa de Educacao Integral (PA 2228/2371 e empenhos
           que nomeiam o programa).

Duas decisoes metodologicas explicitas, que vao na legenda da figura:
  (1) as palavras sao ponderadas pelo VALOR EMPENHADO (R$), nao pela contagem de
      ocorrencias — a figura representa volume financeiro, nao frequencia textual;
  (2) o corpus e' deduplicado por historico distinto antes da ponderacao? NAO:
      como a ponderacao ja e' financeira, cada empenho entra com seu proprio valor,
      o que e' o comportamento correto para representar gasto.

Expressoes consagradas sao tratadas como token unico (tecnica de multiwords do
IRaMuTeQ) para que "novo tempo" ou "alimentacao escolar" nao se dissolvam.
Cor: rampa sequencial de um hue por painel (azul / laranja), steps validados
com scripts/validate_palette.js --ordinal contra fundo branco.
"""
import pandas as pd, numpy as np, glob, os, re, unicodedata
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from wordcloud import WordCloud

BASE = r"C:\Users\01271726297\Desktop\dissertação\Dados pesquisa\dados_empenho_seduc"
DEST = r"C:\Users\01271726297\Desktop\dissertação\Dados pesquisa\graficos_pei"
os.makedirs(DEST, exist_ok=True)
os.chdir(BASE)

COLS = ["unidadeGestora","unidade","despesa","empenho","dataNE","modEmpenho","fu","sfu","prog","PA",
        "noMes","ateoMes","tipAdmin","tipodePoder01","empenhado","reforco","anulacao","saldoEmpenho",
        "empenhosaLiquidar","liquidadosaPagar","pagamentosdoExercicio","emLiquidacao","totalaPagar",
        "liquidadonoExercicio","Ano","anoId","fonte","Mes","AteMes","historico"]
USE = ["PA", "empenhado", "reforco", "anulacao", "Ano", "historico"]

# rampas sequenciais validadas (--ordinal, surface #ffffff): claro -> escuro
RAMPA_A = ["#5598e7", "#2a78d6", "#1c5cab", "#0d366b"]   # azul
RAMPA_B = ["#f08a5c", "#eb6834", "#c04a1e", "#7d2f12"]   # laranja
TINTA, TINTA2, SUPERFICIE = "#0b0b0b", "#52514e", "#ffffff"

MULTIWORDS = [
    "novo tempo", "tempo integral", "educacao integral", "ensino integral",
    "alimentacao escolar", "folha de pagamento", "ensino medio", "ensino fundamental",
    "material de consumo", "material permanente", "auxilio alimentacao", "auxilio transporte",
    "auxilio saude", "projeto de vida", "recursos financeiros", "servicos de terceiros",
    "pessoa juridica", "pessoa fisica", "apoio financeiro", "qualidade do ensino",
    "conselho escolar", "escola do novo tempo", "gratificacao pent", "obras e instalacoes",
    "servidor publico", "encargos sociais", "despesas de exercicios anteriores",
]

STOP = set("""a ao aos as com como da das de do dos e em entre na nas no nos o os ou para per pela
pelas pelo pelos por que se sem sob sobre um uma uns umas num numa ate referente refere referentes
cobertura cobrir despesa despesas valor valores empenho empenha empenhamento empenhado empenhase
estimativo estimativa pagamento pagamentos atender atendimento exercicio exercicios mes meses
periodo conforme processo nota fim afim favor ser sera sendo total parcela parcelas ano anos dia
dias ref reff art artigo inciso lei dar destinado localizada localizado municipio municpio
janeiro fevereiro marco abril maio junho julho agosto setembro outubro novembro dezembro
seducfundeb seduc contrato termo aquisicao prestacao realizacao atendera visando objetivo
programa programas
""".split())

# nomes proprios nao tem valor analitico aqui: os historicos identificam cada escola
# e municipio beneficiario, o que enche a nuvem de antroponimos e toponimos.
_mun = pd.read_csv(r"C:\Users\01271726297\Desktop\dissertação\populacao_ro_ibge.csv", sep=";")
for nome in _mun["NO_MUNICIPIO_IBGE"]:
    base_nome = unicodedata.normalize("NFKD", str(nome).split(" - ")[0].lower())
    base_nome = "".join(c for c in base_nome if not unicodedata.combining(c))
    for tok in re.sub(r"[^a-z\s]", " ", base_nome).split():
        if len(tok) >= 4:
            STOP.add(tok)

# antroponimos que nomeiam escolas estaduais (patronos), observados no corpus
STOP.update("""lydia johnson macedo juscelino kubitschek oliveira clodoaldo almeida marechal rondon
capitao silvio farias alejandro yague mayor heitor villa lobos carmem bueno simon bolivar
cordeiro nunes pimenta brito araujo moura josino candido leal duarte goncalves portinari
paulo freire tancredo neves castelo branco getulio vargas ruy barbosa tiradentes anisio
teixeira monteiro lobato euclides cunha rui carlos gomes maria jose joao antonio francisco
manoel severino orlando freire natalina jorge teixeira princesa isabel padre geovani mendes
adolfo rohl bandeirantes barao rio branco luiz mendes cecilia meireles goncalves dias
""".split())


def limpar(s):
    s = unicodedata.normalize("NFKD", str(s))
    s = "".join(c for c in s if not unicodedata.combining(c)).lower()
    s = re.sub(r"[^a-z\s]", " ", s)
    return re.sub(r"\s+", " ", s).strip()


frames = []
for f in sorted(glob.glob("Empenho_160001_*.csv")):
    d = pd.read_csv(f, sep=";", names=COLS, encoding="utf-8", decimal=",",
                    low_memory=False, usecols=[COLS.index(c) for c in USE])
    d.columns = USE
    frames.append(d)
df = pd.concat(frames, ignore_index=True)
df["PA"] = df["PA"].astype(str)
df["liquido"] = df["empenhado"].fillna(0) + df["reforco"].fillna(0) - df["anulacao"].fillna(0)
df["txt"] = df["historico"].fillna("").map(limpar)
df = df[(df.liquido > 0) & (df.txt.str.len() > 0)].copy()

PAD_PEI = r"novo tempo|educacao integral|ensino integral|tempo integral|\bpei\b|eeemti|\bpent\b"
df["is_pei"] = df.txt.str.contains(PAD_PEI, regex=True) | df.PA.isin(["2228", "2371"])


def pesos(sub, min_docs):
    """Soma o valor empenhado por token, tratando multiwords como token unico.

    `min_docs` exige que o termo ocorra em um numero minimo de empenhos distintos.
    E' o que elimina, sem lista manual, os erros de digitacao do preenchimento
    ('progrma', 'depesa') e os nomes proprios raros que sobrevivem ao STOP.
    """
    acc, docs = {}, {}
    for txt, val in zip(sub.txt.values, sub.liquido.values):
        for mw in MULTIWORDS:
            if mw in txt:
                txt = txt.replace(mw, mw.replace(" ", "_"))
        vistos = set()
        for tok in txt.split():
            if len(tok) < 4 or tok.replace("_", " ") in STOP or tok in STOP:
                continue
            if tok in vistos:      # conta uma vez por empenho: pesa o gasto, nao a redacao
                continue
            vistos.add(tok)
            acc[tok] = acc.get(tok, 0.0) + float(val)
            docs[tok] = docs.get(tok, 0) + 1
    return {k.replace("_", " "): v for k, v in acc.items() if docs[k] >= min_docs}


w_all, w_pei = pesos(df, 60), pesos(df[df.is_pei], 12)


def cor_por_rampa(rampa, freqs):
    vmax = max(freqs.values())
    ordem = {w: i for i, w in enumerate(sorted(freqs, key=freqs.get, reverse=True))}
    def f(word, **kw):
        # magnitude -> step: as maiores recebem o tom mais escuro
        q = freqs[word] / vmax
        idx = 3 if q > 0.5 else 2 if q > 0.2 else 1 if q > 0.06 else 0
        return rampa[idx]
    return f


fonte = None
for cand in ["arial.ttf", "calibri.ttf", "segoeui.ttf"]:
    p = os.path.join(os.environ.get("WINDIR", r"C:\Windows"), "Fonts", cand)
    if os.path.exists(p):
        fonte = p
        break

fig, axes = plt.subplots(1, 2, figsize=(12.6, 6.0), dpi=300)
fig.patch.set_facecolor(SUPERFICIE)

paineis = [
    (axes[0], w_all, RAMPA_A, "A", "Execução orçamentária da SEDUC/RO",
     f"{len(df):,} empenhos  ·  R$ {df.liquido.sum()/1e9:,.2f} bi".replace(",", ".")),
    (axes[1], w_pei, RAMPA_B, "B", "Subcorpus do Programa de Educação Integral",
     f"{int(df.is_pei.sum()):,} empenhos  ·  R$ {df[df.is_pei].liquido.sum()/1e6:,.1f} mi".replace(",", ".")),
]

for ax, freqs, rampa, letra, titulo, sub in paineis:
    wc = WordCloud(width=1500, height=1150, background_color=SUPERFICIE, font_path=fonte,
                   prefer_horizontal=0.92, min_font_size=13, max_font_size=150,
                   relative_scaling=0.55, margin=4, collocations=False,
                   color_func=cor_por_rampa(rampa, freqs), random_state=7)
    wc.generate_from_frequencies(freqs)
    ax.imshow(wc, interpolation="bilinear")
    ax.axis("off")
    ax.set_title(f"{letra}   {titulo}", loc="left", fontsize=11.5, fontweight="bold",
                 color=TINTA, pad=9)
    ax.text(0, -0.035, sub, transform=ax.transAxes, fontsize=9, color=TINTA2, va="top")

fig.subplots_adjust(left=0.012, right=0.988, top=0.90, bottom=0.055, wspace=0.06)
saida = os.path.join(DEST, "nuvem_historicos_empenho_seduc_pei.png")
fig.savefig(saida, dpi=300, facecolor=SUPERFICIE, bbox_inches="tight")
print("[figura]", saida)

top = sorted(w_pei.items(), key=lambda x: -x[1])[:25]
print("\ntop 25 do painel B (R$ empenhado associado ao termo):")
for t, v in top:
    print(f"  {t:<34} {v:>16,.0f}")
