# -*- coding: utf-8 -*-
"""Converte o sobrenome das citações no texto para a grafia da NBR 10520:2023.

`(JANNUZZI, 2021, p. 104)` passa a `(Jannuzzi, 2021, p. 104)`, conforme pedido
do orientador em 01/09/2026. Vale apenas para a citação no corpo do texto: a
lista de REFERENCIAS.md mantém o sobrenome em caixa alta, porque a Emenda 1 de
2025 à NBR 6023 não alterou esse ponto (todos os seus exemplos seguem em caixa
alta).

Uso:  python scripts/padronizar_citacoes.py            # só mostra o que mudaria
      python scripts/padronizar_citacoes.py --aplicar  # grava nos arquivos
"""
import os
import re
import sys
import glob

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Siglas e palavras em caixa alta que NÃO são sobrenome e devem ficar como estão.
PRESERVAR = {
    "ABNT", "NBR", "IBGE", "INEP", "MDS", "SEDUC", "SAGI", "SIDRA", "IPCA",
    "PEI", "BF", "ICE", "IDEB", "IDH", "SAEB", "FNDE", "SIOPE", "UG", "NE",
    "CRAS", "CNS", "DATASUS", "ENEM", "GIEI", "UNIR", "PPGPP", "RO", "DF",
    "PNAE", "PROAFI", "PEALE", "EEEMTI", "BNCC", "CIEP", "CEU", "LC", "PIB",
    "IN", "S",
}

ANO = re.compile(r"\b(1[89]\d{2}|20\d{2})\b")
# Sobrenome em caixa alta: 2+ letras, aceita acento, hífen e apóstrofo.
SOBRENOME = re.compile(r"\b[A-ZÁÀÂÃÉÊÍÓÔÕÚÜÇ][A-ZÁÀÂÃÉÊÍÓÔÕÚÜÇ'’-]{1,}\b")


def capitalizar(nome):
    """MACIEL -> Maciel; D'ASCENZI -> D'Ascenzi; SAINT-EXUPERY -> Saint-Exupery.

    Passa tudo a minúscula uma única vez e levanta a maiúscula na primeira letra
    e depois de cada separador. Aplicar `lower()` por separador, como na versão
    anterior, desfazia a maiúscula já posta pelo separador anterior.
    """
    saida = []
    proxima_maiuscula = True
    for ch in nome.lower():
        if proxima_maiuscula and ch.isalpha():
            saida.append(ch.upper())
            proxima_maiuscula = False
        else:
            saida.append(ch)
            if ch in "'’-":
                proxima_maiuscula = True
    return "".join(saida)


def converter_citacao(interno):
    """Aplica a conversão dentro dos parênteses de uma citação."""
    def troca(m):
        palavra = m.group(0)
        if palavra in PRESERVAR:
            return palavra
        return capitalizar(palavra)

    return SOBRENOME.sub(troca, interno)


def processar(texto):
    """Converte apenas parênteses que contenham ano — o resto fica intocado."""
    alteracoes = []

    def troca(m):
        interno = m.group(1)
        if not ANO.search(interno):
            return m.group(0)
        novo = converter_citacao(interno)
        if novo != interno:
            alteracoes.append(("(%s)" % interno, "(%s)" % novo))
            return "(%s)" % novo
        return m.group(0)

    return re.sub(r"\(([^()]*)\)", troca, texto), alteracoes


def main():
    aplicar = "--aplicar" in sys.argv
    arquivos = sorted(glob.glob(os.path.join(BASE, "capitulos", "*.md")))
    total = 0
    for path in arquivos:
        with open(path, encoding="utf-8") as f:
            texto = f.read()
        novo, alteracoes = processar(texto)
        if not alteracoes:
            continue
        print("== %s (%d)" % (os.path.basename(path), len(alteracoes)))
        vistas = set()
        for antes, depois in alteracoes:
            if antes in vistas:
                continue
            vistas.add(antes)
            print("   %s  ->  %s" % (antes, depois))
        total += len(alteracoes)
        if aplicar:
            with open(path, "w", encoding="utf-8") as f:
                f.write(novo)
    print()
    print("%d citações %s." % (total, "convertidas" if aplicar else "seriam convertidas"))
    if not aplicar:
        print("Rode com --aplicar para gravar.")


if __name__ == "__main__":
    main()
