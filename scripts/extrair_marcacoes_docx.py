# -*- coding: utf-8 -*-
"""Extrai marcacoes (insercoes, exclusoes, destaques) de um .docx revisado.

Uso: python scripts/extrair_marcacoes_docx.py "caminho/arquivo.docx"
Saida: relatorio em texto no stdout, um bloco por paragrafo que tem marcacao.
"""
import sys
import zipfile
from xml.etree import ElementTree as ET

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"


def texto_do_run(run):
    return "".join(t.text or "" for t in run.iter(W + "t"))


def texto_deletado(run):
    return "".join(t.text or "" for t in run.iter(W + "delText"))


def destacado(run):
    rpr = run.find(W + "rPr")
    if rpr is None:
        return None
    hl = rpr.find(W + "highlight")
    if hl is None:
        return None
    val = hl.get(W + "val")
    return None if val in (None, "none") else val


def analisar(caminho):
    z = zipfile.ZipFile(caminho)
    raiz = ET.fromstring(z.read("word/document.xml"))

    blocos = []
    for i, p in enumerate(raiz.iter(W + "p")):
        corrido, inseridos, excluidos, marcados = [], [], [], []

        for filho in p:
            if filho.tag == W + "ins":
                for run in filho.iter(W + "r"):
                    t = texto_do_run(run)
                    if t:
                        inseridos.append(t)
                        corrido.append(t)
            elif filho.tag == W + "del":
                for run in filho.iter(W + "r"):
                    t = texto_deletado(run)
                    if t:
                        excluidos.append(t)
            elif filho.tag == W + "r":
                t = texto_do_run(filho)
                if t:
                    corrido.append(t)
                    cor = destacado(filho)
                    if cor:
                        marcados.append((cor, t))

        if inseridos or excluidos or marcados:
            blocos.append(
                {
                    "n": i,
                    "texto": "".join(corrido).strip(),
                    "ins": inseridos,
                    "del": excluidos,
                    "hl": marcados,
                }
            )
    return blocos


def main():
    caminho = sys.argv[1]
    blocos = analisar(caminho)
    print("Paragrafos com marcacao: %d\n" % len(blocos))
    for b in blocos:
        print("=" * 70)
        print("[p%d] %s" % (b["n"], b["texto"][:400]))
        for t in b["ins"]:
            print("   + INSERIU: %r" % t)
        for t in b["del"]:
            print("   - EXCLUIU: %r" % t)
        for cor, t in b["hl"]:
            print("   * DESTACOU (%s): %r" % (cor, t))
        print()


if __name__ == "__main__":
    main()
