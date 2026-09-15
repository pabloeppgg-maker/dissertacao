# -*- coding: utf-8 -*-
"""Figura 1 do Cap. 6: nuvens de palavras dos históricos de empenho da educação
integral em Rondônia, 2019-2025, nas duas naturezas da Tabela 4.

Painel A — gasto específico da política (classe NÚCLEO de regra_pei.py)
Painel B — repasse ordinário às escolas do programa (classe ESCOLA)

Substitui a versão de nuvem_empenhos_seduc.py (SEDUC inteira × programa), que
comparava o corpus da Secretaria com o subcorpus por um filtro anterior à
validação. Aqui o recorte é o mesmo da série publicada: mesma regra, mesmas
exclusões, e a divisão entre os painéis é a mesma da Tabela 4, de modo que a
figura mostra de que é feito cada um dos dois agregados.

Decisões (vão na nota da figura):
  (1) as palavras são ponderadas pelo VALOR EMPENHADO (R$ nominais), não pela
      contagem de ocorrências: o tamanho representa volume financeiro;
  (2) cada termo conta uma vez por nota, para pesar o gasto e não a redação;
  (3) expressões consagradas viram token único ("novo tempo", "gratificação
      pent"); nomes de escolas, patronos e municípios ficam fora, porque só
      identificam o beneficiário.

Uso:  python nuvem_educacao_integral.py
"""
import glob
import os
import re
import sys
import unicodedata

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from wordcloud import WordCloud

PROJ = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, PROJ)
from regra_pei import classificar

DADOS = os.path.join(PROJ, "Dados pesquisa")
BASE = os.path.join(DADOS, "dados_empenho_seduc")
DEST = os.path.join(DADOS, "graficos_pei")
SAIDA = os.path.join(DEST, "nuvem_historicos_educacao_integral.png")

COLS = ["unidadeGestora", "unidade", "despesa", "empenho", "dataNE", "modEmpenho", "fu", "sfu",
        "prog", "PA", "noMes", "ateoMes", "tipAdmin", "tipodePoder01", "empenhado", "reforco",
        "anulacao", "saldoEmpenho", "empenhosaLiquidar", "liquidadosaPagar",
        "pagamentosdoExercicio", "emLiquidacao", "totalaPagar", "liquidadonoExercicio",
        "Ano", "anoId", "fonte", "Mes", "AteMes", "historico"]
USE = ["PA", "empenho", "empenhado", "reforco", "anulacao", "Ano", "historico"]

# rampas sequenciais (claro -> escuro), as mesmas da versão anterior
RAMPA_A = ["#5598e7", "#2a78d6", "#1c5cab", "#0d366b"]   # azul
RAMPA_B = ["#f08a5c", "#eb6834", "#c04a1e", "#7d2f12"]   # laranja
TINTA, TINTA2, SUPERFICIE = "#0b0b0b", "#52514e", "#ffffff"

MULTIWORDS = [
    "escola do novo tempo", "novo tempo", "tempo integral", "educacao integral",
    "ensino integral", "alimentacao escolar",
    "folha de pagamento", "ensino medio", "ensino fundamental", "material de consumo",
    "material permanente", "projeto de vida", "recursos financeiros",
    "servicos de terceiros", "pessoa juridica", "pessoa fisica", "apoio financeiro",
    "conselho escolar", "obras e instalacoes", "escola da escolha", "formacao introdutoria",
    "modelo escola da escolha", "encargos sociais", "programa de apoio financeiro",
]

STOP = set("""a ao aos as com como da das de do dos e em entre na nas no nos o os ou para per pela
pelas pelo pelos por que se sem sob sobre um uma uns umas num numa ate referente refere referentes
cobertura cobrir despesa despesas valor valores empenho empenha empenhamento empenhado empenhase
estimativo estimativa pagamento pagamentos atender atendimento exercicio exercicios mes meses
periodo conforme processo nota fim afim favor ser sera sendo total parcela parcelas ano anos dia
dias ref reff art artigo inciso lei dar destinado localizada localizado municipio municpio
janeiro fevereiro marco abril maio junho julho agosto setembro outubro novembro dezembro
seducfundeb seduc contrato termo aquisicao prestacao realizacao atendera visando objetivo
programa programas escola escolas estadual unidade unidades conta contas adicional complementar
""".split())

# nomes próprios identificam o beneficiário, não a natureza do gasto
_mun = pd.read_csv(os.path.join(PROJ, "populacao_ro_ibge.csv"), sep=";")
for nome in _mun["NO_MUNICIPIO_IBGE"]:
    base_nome = unicodedata.normalize("NFKD", str(nome).split(" - ")[0].lower())
    base_nome = "".join(c for c in base_nome if not unicodedata.combining(c))
    for tok in re.sub(r"[^a-z\s]", " ", base_nome).split():
        if len(tok) >= 4:
            STOP.add(tok)
STOP.update("""lydia johnson macedo juscelino kubitschek oliveira clodoaldo almeida marechal rondon
capitao silvio farias alejandro yague mayor heitor villa lobos carmem bueno simon bolivar
cordeiro nunes pimenta brito araujo moura josino candido leal duarte goncalves portinari
paulo freire tancredo neves castelo branco getulio vargas ruy barbosa tiradentes anisio
teixeira monteiro lobato euclides cunha rui carlos gomes maria jose joao antonio francisco
manoel severino orlando freire natalina jorge teixeira princesa isabel padre geovani mendes
adolfo rohl bandeirantes barao rio branco luiz mendes cecilia meireles goncalves dias
mirim guajara jaru""".split())


# variantes do mesmo termo (o portal suprime letras acentuadas: GRATIFICAÇÕES -> GRATIFICAES)
SINONIMOS = {
    "escola_do_novo_tempo": "novo_tempo", "gratificaes": "gratificacao",
    "gratificacoes": "gratificacao", "gratificaao": "gratificacao", "formaao": "formacao",
    "educaao": "educacao", "alimentaao": "alimentacao", "aquisiao": "aquisicao",
}
# grafia com acento só na exibição
EXIBIR = {
    "gratificacao": "gratificação", "educacao integral": "educação integral",
    "alimentacao escolar": "alimentação escolar", "formacao": "formação",
    "ensino medio": "ensino médio", "servicos": "serviços", "diarias": "diárias",
    "mobiliario": "mobiliário", "pedagogico": "pedagógico", "pedagogica": "pedagógica",
    "capacitacao": "capacitação", "manutencao": "manutenção", "juridica": "jurídica",
    "publica": "pública", "beneficio": "benefício", "alimentacao": "alimentação",
    "formacao introdutoria": "formação introdutória", "matriculas": "matrículas",
}
STOP.update("""fins rede jiparana jiparanaro guajarmirim guajaramirim vilela brasilia doeste cacoalro
velhoro eeefm eeem eeefm carter adma ione competncia saldo meio tendo outros forma oito nove unica
extra jovem amor objeto oito concernente durante letivo carto crdito parc""".split())


def limpar(s):
    s = unicodedata.normalize("NFKD", str(s))
    s = "".join(c for c in s if not unicodedata.combining(c)).lower()
    s = re.sub(r"[^a-z\s]", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def carregar():
    frames = []
    for f in sorted(glob.glob(os.path.join(BASE, "Empenho_160001_*.csv"))):
        d = pd.read_csv(f, sep=";", names=COLS, encoding="utf-8", decimal=",",
                        low_memory=False, usecols=USE)[USE]   # por NOME
        frames.append(d)
    df = pd.concat(frames, ignore_index=True)
    df["PA"] = df["PA"].astype(str)
    df["liquido"] = df["empenhado"].fillna(0) + df["reforco"].fillna(0) - df["anulacao"].fillna(0)
    df = df[df.liquido > 0].copy()
    df["classe"] = classificar(df)
    df = df[df.classe.isin(["NUCLEO", "ESCOLA"])].copy()
    df["txt"] = df["historico"].fillna("").map(limpar)
    return df[df.txt.str.len() > 0]


def pesos(sub, min_docs):
    """Soma o valor empenhado por termo; multiwords viram token único; cada
    termo conta uma vez por nota; exige presença em `min_docs` notas."""
    acc, docs = {}, {}
    for txt, val in zip(sub.txt.values, sub.liquido.values):
        for mw in MULTIWORDS:
            if mw in txt:
                txt = txt.replace(mw, mw.replace(" ", "_"))
        vistos = set()
        for tok in txt.split():
            tok = SINONIMOS.get(tok, tok)
            if len(tok) < 4 or tok.replace("_", " ") in STOP or tok in STOP:
                continue
            if tok in vistos:
                continue
            vistos.add(tok)
            acc[tok] = acc.get(tok, 0.0) + float(val)
            docs[tok] = docs.get(tok, 0) + 1
    return {EXIBIR.get(k.replace("_", " "), k.replace("_", " ")): v
            for k, v in acc.items() if docs[k] >= min_docs}


def cor_por_rampa(rampa, freqs):
    vmax = max(freqs.values())
    def f(word, **kw):
        q = freqs[word] / vmax
        return rampa[3 if q > 0.5 else 2 if q > 0.2 else 1 if q > 0.06 else 0]
    return f


def main():
    df = carregar()
    nucleo, escola = df[df.classe == "NUCLEO"], df[df.classe == "ESCOLA"]
    w_n, w_e = pesos(nucleo, 8), pesos(escola, 8)

    fonte = None
    for cand in ["arial.ttf", "calibri.ttf", "segoeui.ttf"]:
        p = os.path.join(os.environ.get("WINDIR", r"C:\Windows"), "Fonts", cand)
        if os.path.exists(p):
            fonte = p
            break

    fig, axes = plt.subplots(1, 2, figsize=(12.6, 6.0), dpi=300)
    fig.patch.set_facecolor(SUPERFICIE)
    paineis = [
        (axes[0], w_n, RAMPA_A, "A", "Gasto específico da política",
         f"{len(nucleo):,} notas  ·  R$ {nucleo.liquido.sum()/1e6:.1f} mi nominais"),
        (axes[1], w_e, RAMPA_B, "B", "Repasse ordinário às escolas do programa",
         f"{len(escola):,} notas  ·  R$ {escola.liquido.sum()/1e6:.1f} mi nominais"),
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
        # "1,158 notas · R$ 66.0 mi" -> "1.158 notas · R$ 66,0 mi"
        sub = re.sub(r"(\d)\.(\d) mi", r"\1|\2 mi", sub.replace(",", ".")).replace("|", ",")
        ax.text(0, -0.035, sub, transform=ax.transAxes, fontsize=9,
                color=TINTA2, va="top")
    fig.subplots_adjust(left=0.012, right=0.988, top=0.90, bottom=0.055, wspace=0.06)
    os.makedirs(DEST, exist_ok=True)
    fig.savefig(SAIDA, dpi=300, facecolor=SUPERFICIE, bbox_inches="tight")
    print("[figura]", SAIDA)

    for nome, w, sub in (("NÚCLEO", w_n, nucleo), ("ESCOLA", w_e, escola)):
        tot = sub.liquido.sum()
        print(f"\n{nome}: {len(sub):,} notas, R$ {tot/1e6:,.1f} mi — 15 termos de maior peso (% do valor):")
        for k, v in sorted(w.items(), key=lambda x: -x[1])[:15]:
            print(f"  {k:<28} {v/tot*100:5.1f}%")


if __name__ == "__main__":
    main()
