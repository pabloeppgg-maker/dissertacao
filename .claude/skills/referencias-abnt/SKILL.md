---
name: referencias-abnt
description: Use esta skill sempre que for criar, corrigir, ordenar ou conferir uma entrada da lista de referências da dissertação (REFERENCIAS.md) conforme a ABNT NBR 6023:2018 com a Emenda 1:2025, ou quando o usuário pedir para "colocar nas referências", "formatar a referência", "conferir as referências", "ver se está na ABNT", "a bibliografia está certa?", ou mencionar referência de livro, artigo, tese, lei, decreto, portaria, painel de dados ou mensagem eletrônica. Dispare também toda vez que uma fonte nova entrar num capítulo (a citação no texto pede uma entrada na lista) e antes de gerar o .docx de entrega, para rodar o verificador de ordem, forma e cruzamento citação ↔ referência. Não é para citações no corpo do texto (isso é a skill citar-com-pagina); é para a lista final.
---

# Referências conforme a ABNT (NBR 6023:2018 + Emenda 1:2025)

Objetivo: cada entrada de `REFERENCIAS.md` sai com os elementos certos, na ordem certa e com a pontuação certa; a lista fica em ordem alfabética; e toda citação dos capítulos tem uma entrada, e vice-versa. O orientador enviou a Emenda 1:2025 e revisa "os detalhes"; uma referência mal formada é o tipo de erro que ele aponta primeiro.

Os modelos por tipo de documento, as regras gerais e o resumo do que a Emenda mudou estão em `references/modelos-nbr6023.md`. Leia a seção do tipo de documento antes de escrever uma entrada; não formate de memória, porque as diferenças entre as versões da norma (travessão de repetição, `et al.`, ordem DOI/URL, `[Constituição (1988)]`) são justamente o que muda.

## Fluxo para uma entrada nova ou corrigida

1. **Identifique o tipo de documento** (livro, capítulo, artigo, tese, evento, legislação, painel de dados, mensagem eletrônica, norma). O tipo decide quais elementos são essenciais. Em dúvida entre dois tipos (um relatório de órgão público publicado como PDF; uma lei consultada no site do Planalto), escolha pelo que o documento *é*, e trate o suporte (on-line) como complemento.

2. **Colha os dados na fonte, não na memória.** Abra o PDF em `literatura/` (folha de rosto, ficha catalográfica, cabeçalho do artigo) ou a página do periódico, e copie de lá: grafia exata do título e subtítulo, todos os prenomes, volume, número, páginas inicial e final, mês, DOI. Se o PDF não estiver no acervo, pare e diga que a fonte precisa ser adicionada antes (regra do `CLAUDE.md`); uma referência "de cabeça" costuma errar volume, número ou ano, e é indistinguível de uma certa até alguém conferir.

3. **Monte a entrada com o modelo do tipo** em `references/modelos-nbr6023.md`, respeitando as convenções do projeto (seção 13 do mesmo arquivo): prenomes por extenso, todos os autores, `(org.)` minúsculo, sem negrito, travessão `—` entre tipo e instituição em teses, data de acesso igual à data do download.

4. **Insira no lugar certo de `REFERENCIAS.md`:** ordem alfabética pela entrada, ignorando acentos; mesma entrada por ano crescente; mesma entrada e mesmo ano com letra (`2024a`, `2024b`), que também precisa ir para as citações no texto. Uma referência por parágrafo, linha em branco entre elas.

5. **Garanta a citação correspondente no texto** na forma da NBR 10520:2023, `(Sobrenome, ano, p. x)`, sobrenome em caixa baixa. Se a fonte é uma lei, a citação é `(Brasil, 2023)` ou `(Rondônia, 2023)`; mencionar só o número da lei no texto não substitui a citação.

6. **Rode o verificador** e corrija o que ele apontar:

   ```bash
   python .claude/skills/referencias-abnt/scripts/conferir_referencias.py
   ```

   Ele confere ordem, homônimos sem letra, duplicatas, ponto final, meses, `Disponível em` sem `Acesso em`, entrada `SIGLA — NOME`, grafia de `et al.`, `In:`, `(org.)`, DOI com URL, e cruza as citações dos capítulos com a lista nos dois sentidos. Sai com código 1 quando há apontamento.

7. **Mostre ao usuário a entrada final e a origem de cada dado** (qual PDF, qual página da folha de rosto), no formato:

   ```
   Entrada: SOBRENOME, Nome. Título... ano.
   Tipo: artigo de periódico (modelo 4)
   Dados conferidos em: literatura/Autor - Ano - Título.pdf, cabeçalho da p. 1
   Citação no texto: (Sobrenome, ano)
   Posição na lista: entre X e Y
   ```

## Fluxo para conferir a lista inteira

Antes de gerar o `.docx` de entrega, ou quando o usuário pedir "confere as referências":

1. Rode `conferir_referencias.py` e leia os apontamentos por tipo, na ordem em que saem (ordem → forma → cruzamento).
2. Trate os apontamentos de **forma** e **ordem** diretamente: são mecânicos e a norma não deixa escolha.
3. Os apontamentos de **cruzamento** exigem julgamento, e por isso são decisão do usuário, não sua:
   - `SEM REFERÊNCIA` pode ser uma fonte que falta na lista, **ou** um falso positivo do verificador, que lê "(Salvador, 1950)" como citação. Diga qual é qual e proponha a entrada só para os casos reais, sempre pelo fluxo acima (PDF em mãos).
   - `NÃO CITADA` pode ser uma obra que ficou na lista depois de um corte no texto (retirar), **ou** uma lei mencionada só pelo número (acrescentar a citação `(Brasil, ano)` no texto), **ou** uma obra que o autor pretende citar em seção ainda por escrever (manter e avisar).
4. Depois das correções, rode de novo até sair `OK`, e registre no `STATUS.md` o que foi decidido nos casos de cruzamento.

## O que esta skill não faz

- Não decide se uma fonte deve ser citada nem onde (mérito é do autor e da skill `revisar-texto`).
- Não confere o número de página de uma citação no corpo do texto (skill `citar-com-pagina`).
- Não aplica a Emenda a tipos que ela não alcança: se o documento for de um tipo sem modelo em `references/modelos-nbr6023.md` (partitura, documento cartográfico, jurisprudência com relator), diga que o modelo precisa ser conferido na norma completa, que não está no acervo.
