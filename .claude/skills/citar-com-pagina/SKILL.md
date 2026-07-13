---
name: citar-com-pagina
description: Use esta skill sempre que o usuário pedir uma citação, trecho, ideia ou dado extraído de um artigo/livro em PDF da pasta de literatura, ou sempre que você (Claude) for inserir uma citação em ABNT em um capítulo da dissertação. Dispare também quando o usuário mencionar "citar", "página", "conforme o autor", "segundo X", ou pedir para verificar/conferir uma citação já escrita. NUNCA insira uma citação de página sem ter confirmado o número exato no PDF de origem.
---

# Citar com página exata

Objetivo: eliminar citações com página "chutada" ou aproximada. Toda citação inserida em um capítulo precisa remeter a uma página real, verificada no PDF de origem.

## Fluxo obrigatório

1. **Localizar o PDF de origem** na pasta de literatura configurada (ver caminho em CLAUDE.md, normalmente `/literatura/`). Se o PDF não existir na pasta, PARE e informe ao usuário que a fonte precisa ser adicionada antes de citar — nunca cite de memória.

2. **Extrair o texto com paginação**. Use uma ferramenta que preserve a numeração de página do PDF (ex.: `pdftotext -layout arquivo.pdf` mantendo quebras de página, ou leitura página a página). Não confie em resumos ou fichamentos anteriores para o número da página — sempre volte ao PDF bruto.

3. **Localizar o trecho exato** que sustenta a afirmação que o usuário quer citar. Se o mesmo argumento aparecer em mais de uma página, escolha a passagem mais direta e registre a página correspondente a ela especificamente — não a página onde o capítulo começa.

4. **Formatar em ABNT**, incluindo:
   - Citação direta curta (até 3 linhas): entre aspas, no corpo do texto — `(SOBRENOME, ano, p. XX)`
   - Citação direta longa (mais de 3 linhas): recuo de 4cm, sem aspas, fonte menor — mesma referência de página
   - Citação indireta/paráfrase: sem aspas, mas ainda com página quando o dado for específico (estatística, definição, classificação) — `(SOBRENOME, ano, p. XX)`

5. **Se não conseguir determinar a página com confiança** (ex.: PDF sem OCR, texto escaneado, numeração inconsistente entre o PDF e a edição impressa), diga isso explicitamente ao usuário em vez de estimar. Uma citação sem página confirmada deve ser marcada no texto como `[VERIFICAR PÁGINA]` para revisão manual — nunca apresentada como se estivesse conferida.

## O que esta skill NÃO faz

- Não resume o artigo inteiro (isso é outra tarefa — ver skill/agente de mapeamento teórico, se configurado)
- Não decide sozinha se a citação é relevante teoricamente — isso é decisão do usuário ou de uma etapa de mapeamento teórico anterior
- Não usa fontes fora da pasta de literatura sem confirmação explícita do usuário

## Formato de saída esperado

Ao entregar uma citação, sempre mostre:
```
Trecho: "..."
Fonte: SOBRENOME, Ano, p. XX
Arquivo: nome_do_arquivo.pdf
Confiança na página: [confirmada / aproximada — requer checagem manual]
```
