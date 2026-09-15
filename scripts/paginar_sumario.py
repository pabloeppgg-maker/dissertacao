# -*- coding: utf-8 -*-
"""Apura no Word os números de página do sumário e das listas manuais.

O orientador recusou o campo TOC ("esse sumário feito automaticamente é uma
desgraça, ele não vai acertar nunca", áudio de 07/09/2026), então o sumário é
montado à mão por md2docx.py. As listas de quadros, gráficos e
tabelas seguem o mesmo formato desde 14/09/2026. Números de página escritos à
mão, porém, envelhecem a cada edição do texto; este script os reapura.

Como funciona, em três passadas:

1. gera o .docx (o sumário sai com '00' na primeira vez);
2. abre no Word, atualiza os campos restantes, repagina e lê a página de cada
   título, guardando o resultado em scripts/paginas-sumario.json;
3. gera o .docx de novo, agora com os números certos.

A troca de '00' pelo número real não muda a quebra de linha de nenhuma entrada
(a página fica sozinha na tabulação da direita), de modo que a paginação medida
na passada 2 continua valendo na 3.

Requer Word instalado e o pacote pywin32.

Uso:  python scripts/paginar_sumario.py [AAAA-MM-DD]
"""
import json
import os
import re
import subprocess
import sys
import datetime

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(BASE, "scripts", "paginas-sumario.json")

# wdActiveEndAdjustedPageNumber: a página como o leitor a vê, já considerando o
# reinício de contagem das seções (e não o índice físico da folha).
WD_PAGINA_VISIVEL = 1
# OutlineLevel dos parágrafos de corpo de texto; títulos vêm de 1 a 9.
WD_CORPO_DE_TEXTO = 10
# Estilos que md2docx.py aplica às legendas; a chave é o rótulo ("Gráfico 3").
ESTILOS_DE_LEGENDA = ("Legenda-Ilustracao", "Legenda-Tabela")
RE_ROTULO = re.compile(r"^((?:Quadro|Gráfico|Figura|Tabela)\s+\d+)\b")


def gerar_docx(data):
    print("- gerando o .docx...")
    r = subprocess.run([sys.executable, os.path.join(BASE, "scripts", "md2docx.py"), data],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode != 0:
        sys.exit("md2docx.py falhou:\n" + (r.stderr or r.stdout))
    return os.path.join(BASE, "dissertacao_para_conferencia_%s.docx" % data)


def chave(texto):
    """Mesma chave usada por md2docx.py: o número da seção, ou o título."""
    m = re.match(r"^(\d+(?:\.\d+)*)\s+(.*)$", texto)
    return m.group(1) if m else texto


def medir(caminho):
    import win32com.client

    print("- abrindo no Word para repaginar...")
    app = win32com.client.DispatchEx("Word.Application")   # instância própria: nunca a do usuário
    app.Visible = False
    app.DisplayAlerts = False
    doc = app.Documents.Open(caminho)
    try:
        doc.Fields.Update()
        for i in range(1, doc.TablesOfContents.Count + 1):
            doc.TablesOfContents(i).Update()
        doc.Repaginate()

        paginas, vistos = {}, set()
        for par in doc.Paragraphs:
            texto = par.Range.Text.strip().replace("\r", "")
            if not texto:
                continue
            if par.OutlineLevel < WD_CORPO_DE_TEXTO:
                k = chave(texto)
            elif par.Style.NameLocal in ESTILOS_DE_LEGENDA:
                m = RE_ROTULO.match(texto)
                if not m:
                    continue
                k = re.sub(r"\s+", " ", m.group(1))
            else:
                continue
            if k in vistos:      # o sumário repete os títulos; vale a 1ª ocorrência
                continue
            vistos.add(k)
            paginas[k] = int(par.Range.Information(WD_PAGINA_VISIVEL))
        return paginas
    finally:
        doc.Close(SaveChanges=False)
        app.Quit()


def main():
    data = sys.argv[1] if len(sys.argv) > 1 else datetime.date.today().isoformat()

    caminho = gerar_docx(data)
    paginas = medir(caminho)
    if not paginas:
        sys.exit("Nenhum título encontrado: o Word não reconheceu os estilos de título.")

    with open(CACHE, "w", encoding="utf-8") as f:
        json.dump(paginas, f, ensure_ascii=False, indent=2, sort_keys=True)
    print("- %d títulos e legendas medidos -> %s" % (len(paginas), os.path.relpath(CACHE, BASE)))

    caminho = gerar_docx(data)
    print("\nSUMÁRIO PAGINADO:", caminho)
    print("Sumário e listas já estão paginados no arquivo; nada a atualizar no Word.")


if __name__ == "__main__":
    main()
