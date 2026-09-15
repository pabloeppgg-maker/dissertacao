# Modelos de referência — NBR 6023:2018 com a Emenda 1:2025

Fonte da norma no projeto: `orientações/ABNT_6023_2025_REFERÊNCIAS.pdf` (é só a **Emenda 1**, de 21/05/2025, 11 páginas; o corpo da NBR 6023:2018 não está no acervo). Quando um caso não estiver coberto aqui, diga isso ao usuário em vez de inventar um formato.

## Sumário

1. Regras gerais (valem para todo tipo)
2. Livro no todo
3. Capítulo ou parte de livro
4. Artigo de periódico
5. Tese, dissertação, TCC
6. Trabalho em evento
7. Legislação (lei, decreto, portaria, lei complementar)
8. Documento de órgão público, painel de dados, base de dados
9. Mensagem eletrônica, resposta a pedido via LAI
10. Norma técnica
11. Documento sem autor, sem local, sem data
12. O que a Emenda 1:2025 mudou
13. Convenções deste projeto

---

## 1. Regras gerais

**Entrada (autoria).** SOBRENOME em caixa alta, vírgula, prenomes por extenso ou abreviados, mas de forma **uniforme na lista inteira** (este projeto usa prenomes por extenso). Autores separados por ponto e vírgula e espaço. Sobrenomes compostos e de parentesco ficam juntos: `LIMA FILHO, Domingos Leite`; `CASTELO BRANCO, Camilo`. Partículas (de, da, dos) ficam depois dos prenomes: `SILVA, Cintia Adélia da`.

**Quantidade de autores.** A NBR 6023:2018 (8.1.1.1) manda indicar **todos**; permite abreviar com `et al.` quando houver quatro ou mais, "quando necessário". Escolha uma regra e mantenha na lista toda. Este projeto **lista todos os autores** (ex.: MONNERAT, com cinco). Na citação no texto, `et al.` a partir de quatro autores (NBR 10520:2023).

**Organizador, coordenador, editor.** Depois do nome, entre parênteses, em minúscula e no singular, mesmo que sejam vários: `(org.)`, `(coord.)`, `(ed.)`. Nunca `(orgs.)` ou `(Org.)`.

**Entidade (pessoa jurídica).** Entrada pelo nome por extenso em caixa alta **ou** pela sigla, quando esta é a forma conhecida: `IBGE.` ou `INSTITUTO BRASILEIRO DE GEOGRAFIA E ESTATÍSTICA.` Nunca `IBGE — INSTITUTO ...`. Órgão da administração direta entra pela jurisdição: `BRASIL. Ministério da Educação.`; `RONDÔNIA. Secretaria de Estado da Educação.`

**Título e subtítulo.** Separados por dois-pontos; só a primeira palavra e nomes próprios com inicial maiúscula.

**Destaque do título (8.2).** Opcional na norma, mas, se usado, uniforme em toda a lista. **Este projeto usa negrito** (decisão de 15/09/2026, seguindo a prática do orientador em Maciel et al., 2024), em `**…**` no `.md`, que o `md2docx.py` converte. O negrito recai sobre o título da obra **no todo**, e o subtítulo (depois de `: `) fica sem destaque:

| Tipo | Vai em negrito |
|---|---|
| Livro, tese, documento no todo, painel, mensagem | o título (não o subtítulo) |
| Artigo | o **título do periódico** (com o seu subtítulo, se houver, sem destaque) |
| Capítulo | o **título do livro**, não o do capítulo |
| Trabalho em evento | `Anais [...]` |
| Lei/decreto publicados em diário | o **nome do diário** (`Diário Oficial da União`) |
| Portaria ou norma consultada avulsa (sem diário) | a designação do ato (`Portaria nº 1.861, de 15 de fevereiro de 2024`) |
| Obra sem autor (entrada pelo título) | nada: a primeira palavra em caixa alta já é o destaque |

O verificador aponta entrada sem negrito, com mais de um trecho em negrito, ou com o subtítulo dentro do negrito.

**Edição.** A partir da segunda: `2. ed.`; `3. ed. rev. e ampl.` Não se escreve "1. ed.".

**Local.** Cidade como está no documento. Homônimas recebem a UF: `Valença, BA`. Sem local: `[S. l.]`. Brasília sempre `Brasília, DF`.

**Editora.** Sem "Editora", "Ltda.", "S.A.": `Cortez`, `Vozes`, `Autores Associados`. Exceção: quando a palavra faz parte do nome (`Editora UFRJ`, `Editora Fiocruz`). Editora igual ao autor-entidade não se repete. Sem editora: `[s. n.]`.

**Data.** Ano obrigatório. Sem ano certo: `[2019?]`, `[ca. 2019]`, `[2019 ou 2020]`, `[entre 2015 e 2019]`; nunca "s.d.". Meses abreviados pelas três primeiras letras seguidas de ponto, exceto maio: `jan. fev. mar. abr. maio jun. jul. ago. set. out. nov. dez.` Bimestre: `jan./fev.`; trimestre: `abr./jun.`

**Páginas.** `p. 17-31` (hífen, sem espaços). Obra no todo: número de páginas é complementar (`213 p.`), não obrigatório.

**DOI e URL.** `DOI: 10.1590/xxxx.` (só o identificador). Documento consultado on-line: `Disponível em: URL. Acesso em: 15 maio 2026.` A data de acesso é obrigatória sempre que houver URL. O DOI pode vir sem URL; se houver os dois, DOI antes.

**Pontuação e fecho.** Elementos separados por ponto e espaço; toda referência termina com ponto. Sem `p.` final quando o último elemento é DOI/URL/acesso.

**Ordem da lista.** Alfabética pela entrada, letra por letra, ignorando acentos e artigos iniciais. Mesma entrada: por ano crescente; mesma entrada e mesmo ano: por título, com letra ao ano (`2024a`, `2024b`), que se repete nas citações. Jurisdição (`BRASIL`, `RONDÔNIA`): as várias obras ficam em ordem cronológica.

**Referência nunca de memória.** Todo dado (título exato, prenomes, volume, número, páginas, DOI) sai do PDF em `literatura/`, da folha de rosto ou da página do periódico. Se o PDF não existe no acervo, a fonte não entra na lista antes de ser adicionada (regra do `CLAUDE.md`).

## 2. Livro no todo

Essenciais: AUTOR. **Título**: subtítulo. edição. Local: Editora, ano.

```
NETTO, José Paulo. **Introdução ao estudo do método de Marx**. São Paulo: Expressão Popular, 2011.
CURY, Carlos Roberto Jamil. **Educação e contradição**: elementos metodológicos para uma teoria crítica do fenômeno educativo. 7. ed. São Paulo: Cortez, 2000.
MARX, Karl. **Contribuição à crítica da economia política**. Tradução de Florestan Fernandes. 2. ed. São Paulo: Expressão Popular, 2008.
```

Tradução, série, ISBN, número de páginas são complementares; quando entram, ficam nesta ordem: tradução depois do título; número de páginas e série depois do ano. Exemplo da Emenda 1:2025 (8.6.1): `JAMES, E. L. **Cinquenta tons de cinza**. Tradução: Adalgisa Campos da Silva. Rio de Janeiro: Intrínseca, 2012. (Trilogia cinquenta tons de cinza, 1).`

E-book: acrescentar `E-book (213 p.).` depois do ano e, se on-line, `Disponível em: ... Acesso em: ...`.

## 3. Capítulo ou parte de livro

AUTOR DA PARTE. Título da parte. **In:** AUTOR DO LIVRO (org.). Título do livro. edição. Local: Editora, ano. p. inicial-final.

```
FRIGOTTO, Gaudêncio. O enfoque da dialética materialista histórica na pesquisa educacional. In: FAZENDA, Ivani (org.). **Metodologia da pesquisa educacional**. 12. ed. São Paulo: Cortez, 2010. p. 69-90.
GUBA, Egon G.; LINCOLN, Yvonna S. Competing paradigms in qualitative research. In: DENZIN, Norman K.; LINCOLN, Yvonna S. (ed.). **Handbook of qualitative research**. Thousand Oaks: Sage, 1994. p. 105-117.
```

Quando o autor da parte é o mesmo do livro, a NBR 6023:2018 já **não** usa o travessão de repetição: repete-se o nome.

## 4. Artigo de periódico

AUTOR. Título do artigo. **Título do periódico**, Local, v., n., p. inicial-final, mês(es) abreviado(s) ano. DOI (se houver).

```
CAVALIERE, Ana Maria. Tempo de escola e qualidade na educação pública. **Educação & Sociedade**, Campinas, v. 28, n. 100, p. 1015-1035, out. 2007.
BARCELOS, Renata Gerhardt de; MOLL, Jaqueline. Educação integral e democracia: contextos, referências e conceitos em um campo em disputas. **Revista da FAEEBA**: Educação e Contemporaneidade, Salvador, v. 32, n. 70, p. 17-31, abr./jun. 2023.
CHAGAS, Marcos Antonio Macedo das. CIEPs: referência de educação integral em meio às ações neoliberais. **Educação em Revista**, Marília, v. 24, e023012, 2023. DOI: 10.36311/2236-5192.2023.v24.e023012.
```

Artigo com identificador eletrônico no lugar de páginas (`e023012`, `e03304`): o identificador ocupa o lugar das páginas, como no Exemplo 8 da Emenda (7.7.6). Periódico só on-line sem local: omite-se o local. `ano 8, n. 16` quando o periódico numera por ano em vez de volume.

## 5. Tese, dissertação, TCC

AUTOR. Título: subtítulo. ano de depósito. Tipo (Grau em Área) — Instituição, Local, ano de defesa. (A norma usa travessão entre o tipo e a instituição; este projeto grafa `—`, como já está em `REFERENCIAS.md`.)

```
CARVALHO, Francisco Roberto da Silva de. **Educação integral no município de Ariquemes**: uma leitura curricular do Programa Escola do Novo Tempo — Ensino Médio em Tempo Integral. 2018. Dissertação (Mestrado em Educação) — Universidade Federal de Rondônia, Porto Velho, 2018.
MUSIAU, Paulo Malicka. **Escola do Novo Tempo**: o ensino de período integral no estado de Rondônia, uma parceria público-privada (de 2017 a 2022). 2025. Tese (Doutorado em Educação) — Universidade do Vale do Rio dos Sinos, São Leopoldo, 2025.
```

O número de folhas (`120 f.`) é complementar. Orientador é complementar (`Orientador: ...` após o tipo). Se consultada on-line, acrescentar `Disponível em: ... Acesso em: ...`.

## 6. Trabalho em evento

Redação da **Emenda 1:2025** (7.8.4.1): AUTOR. Título do trabalho. **In:** NOME DO EVENTO, numeração., ano, Local. Título do documento (Anais [...]). Local: Editora, ano. p. inicial-final.

```
OCCHI, Bruno et al. A nova gestão pública e o estado de bem-estar na CF/1988: diferentes perspectivas sobre o papel do Estado. In: ENCONTRO BRASILEIRO DE ADMINISTRAÇÃO PÚBLICA, 9., 2022, São Paulo. **Anais [...]**. São Paulo: Sociedade Brasileira de Administração Pública, 2022. p. 1-15.
```

Trabalho de evento publicado em periódico (7.8.4.2, Emenda): referencia-se como artigo e acrescenta-se nota ao fim: `Trabalho apresentado no 3º Congresso ..., 2006, Brasília, DF.`

## 7. Legislação

JURISDIÇÃO. Tipo, número e data por extenso. Ementa. **Publicação**: título do diário, local, data (dia mês. ano). Se consultada on-line: Disponível em / Acesso em.

```
BRASIL. Lei nº 14.601, de 19 de junho de 2023. Institui o Programa Bolsa Família. **Diário Oficial da União**: seção 1, Brasília, DF, 20 jun. 2023.
BRASIL. Decreto nº 12.064, de 17 de junho de 2024. Regulamenta a Lei nº 14.601, de 19 de junho de 2023, que institui o Programa Bolsa Família. **Diário Oficial da União**: seção 1, Brasília, DF, 18 jun. 2024.
RONDÔNIA. Lei Complementar nº 1.214, de 21 de dezembro de 2023. Institui o Programa de Educação Integral — PEI no âmbito do Estado de Rondônia e revoga a Lei nº 4.202, de 2017. **Diário Oficial do Estado de Rondônia**, Porto Velho, 21 dez. 2023.
RONDÔNIA. Secretaria de Estado da Educação. **Portaria nº 1.861, de 15 de fevereiro de 2024**. Regulamenta o Programa de Educação Integral. Porto Velho: SEDUC, 2024.
```

Constituição (Exemplo 1 da Emenda, 7.11.2): `BRASIL. [Constituição (1988)]. **Constituição da República Federativa do Brasil de 1988**. Brasília, DF: Presidência da República, [2016]. Disponível em: ... Acesso em: ...`

Citação no texto de legislação: `(Brasil, 2023)`, `(Rondônia, 2023)`. Duas normas da mesma jurisdição e ano: `(Rondônia, 2024a)` e `(Rondônia, 2024b)`, com a letra também na lista. Mencionar a lei só pelo número no corpo do texto ("a Lei nº 14.601/2023") **não substitui** a citação autor-data se a lei está na lista de referências.

## 8. Documento de órgão público, painel de dados, base de dados

Entrada pela jurisdição + órgão, ou pela entidade. Painéis e bases on-line seguem 7.20 (documento eletrônico), redação da Emenda: autor, título, versão (se houver), local, data, e `Disponível em / Acesso em`.

```
BRASIL. Ministério do Desenvolvimento e Assistência Social, Família e Combate à Fome. **VIS Data 3**: painel de indicadores da Secretaria de Avaliação, Gestão da Informação e Cadastro Único (SAGI): Programa Bolsa Família e Programa Auxílio Brasil. Brasília, DF: MDS, 2026. Disponível em: https://aplicacoes.mds.gov.br/sagi/vis/data3/. Acesso em: 15 maio 2026.
IBGE. **Índice Nacional de Preços ao Consumidor Amplo (IPCA)**: número-índice (base: dezembro de 1993 = 100). Sistema IBGE de Recuperação Automática (SIDRA), tabela 1737. Rio de Janeiro: IBGE, 2026. Disponível em: https://sidra.ibge.gov.br/tabela/1737. Acesso em: 23 jul. 2026.
RONDÔNIA. Controladoria-Geral do Estado. **Portal da Transparência do Estado de Rondônia**: despesas por empenho, Unidade Gestora 160001 (Secretaria de Estado da Educação), exercícios 2019 a 2025. Porto Velho, 2025. Disponível em: https://transparencia.ro.gov.br/. Acesso em: 10 ago. 2026.
```

Conjunto de dados baixado (CSV, planilha): tratar como documento eletrônico, com a descrição física do meio no fim (`1 arquivo CSV`), quando ajudar a identificar.

## 9. Mensagem eletrônica, resposta a pedido via LAI

Exemplo 9 da Emenda (7.20): `ALMEIDA, M. P. S. **Fichas para MARC**. Destinatário: Maria Teresa Reis Mendes. 12 jan. 2002. 1 mensagem eletrônica.`

Resposta institucional a pedido de acesso à informação, como usada neste projeto:

```
RONDÔNIA. Secretaria de Estado da Educação. Gerência de Educação Integral. **Resposta à solicitação de acesso às informações e aos dados**: Programa de Educação Integral (PEI). Destinatário: João Pablo Claudino Lima. Porto Velho, 11 set. 2026. 1 mensagem eletrônica e 4 anexos. Resposta a requerimento formulado com fundamento na Lei nº 12.527, de 18 de novembro de 2011.
```

Citação no texto: `(Rondônia, 2026)`. Mensagens pessoais só se referenciam com autorização do remetente; a norma recomenda uso apenas quando não houver fonte publicada.

## 10. Norma técnica

`ASSOCIAÇÃO BRASILEIRA DE NORMAS TÉCNICAS. **ABNT NBR 6023**: informação e documentação: referências: elaboração. Rio de Janeiro: ABNT, 2018.`
Emenda: `ASSOCIAÇÃO BRASILEIRA DE NORMAS TÉCNICAS. **ABNT NBR 6023:2018/Em1:2025**: informação e documentação: referências: elaboração: emenda 1. Rio de Janeiro: ABNT, 2025.`

## 11. Sem autor, sem local, sem data

- Sem autor: entrada pelo **título**, com a primeira palavra em caixa alta: `A GAME of Thrones: the board game. 2nd ed. Roseville, 2017. 1 jogo eletrônico.` (Exemplo 3 da Emenda, 7.20). Artigo de jornal sem autoria assinada segue o mesmo padrão.
- Sem local: `[S. l.]`. Sem editora: `[s. n.]`. Sem local e sem editora: `[S. l.: s. n.]`.
- Sem data: nunca deixar em branco; usar a data provável entre colchetes (`[2019?]`) ou o copyright (`c2017`).

## 12. O que a Emenda 1:2025 mudou (em relação à NBR 6023:2018)

Só o que pode alcançar esta dissertação; o resto da Emenda trata de documentos sonoros, tridimensionais, cartográficos e jurisprudência.

| Item | Mudança |
|---|---|
| 7.2.2 (livro, elementos complementares) | Exemplos reescritos: `E-book (213 p.)`, série entre parênteses, ISBN, DOI, `Disponível em / Acesso em` nessa ordem. |
| 7.7.1 a 7.7.4 (periódico no todo, coleção, fascículo) | Redação dos essenciais: título, local, editora, datas de início e encerramento (`1939- .`), período consultado; suplementos e números especiais **depois da data**. |
| 7.7.5 e 7.7.6 (artigo) | Exemplos com `Suplemento 3.` após a data e artigo com identificador eletrônico (`e03304`) no lugar das páginas, seguido de DOI e URL. |
| 7.8 (eventos) | Essenciais reescritos: nome do evento, numeração, ano e local, título do documento, dados de publicação; trabalho de evento em periódico ganha nota "Trabalho apresentado no ...". |
| 7.11.2 (legislação) | Constituição com `[Constituição (1988)]` e data de consulta; decreto-lei em coletânea com `In: VADE mecum`. |
| 7.11.3 e 7.11.4 (jurisprudência) | Essenciais: jurisdição em maiúsculas, corte, turma entre parênteses, tipo e número, ementa, relator, `julgado em` data abreviada, publicação. |
| 7.20 (documento eletrônico) | Essenciais: autor, título, versão/edição, local, data, descrição do meio. Novos exemplos: matéria de site (`Poder 360, 6 abr. 2023`), mensagem eletrônica com `Destinatário:`. |
| 8.4.1 (local homônimo) | `Valença, BA` / `Valença, RJ`. |
| 8.6.1 (tradução e série) | `Tradução: Nome.` e `(Série, número).` |
| Tabela de abreviaturas | Ajustes menores. |

Nada na Emenda altera: caixa alta no sobrenome, ordem alfabética, meses abreviados, `et al.`, `(org.)`, pontuação. A NBR **10520:2023** (citações) é outra norma: sobrenome no texto em caixa **baixa** (`(Jannuzzi, 2021, p. 104)`), já adotada nos capítulos; a lista de referências continua em caixa alta.

## 13. Convenções deste projeto (decididas com o orientador)

- Lista em `REFERENCIAS.md`, uma referência por parágrafo (linha em branco entre elas); título em **negrito** conforme a tabela da seção 1, sem itálico; o `md2docx.py` a leva ao `.docx` sem recuo de primeira linha e em espaço simples.
- Prenomes por extenso. Todos os autores listados. `(org.)` minúsculo.
- Citação no texto pela NBR 10520:2023: `(Sobrenome, ano, p. x)`; vários autores separados por ponto e vírgula; `et al.` a partir do quarto.
- `apud` só quando o original é inacessível; entra na lista apenas a obra consultada (o Cap. 6 cita Lowi e Lasswell no original; Caps. 1 e 5 ainda têm `Laswell, 1936 apud Souza, 2006` — pendência registrada no `STATUS.md`).
- Toda entrada corresponde a pelo menos uma citação, e toda citação a uma entrada. O verificador `scripts/conferir_referencias.py` aponta os dois sentidos.
- Data de acesso: a do dia em que o dado foi baixado (VIS Data: 15 maio 2026; SIDRA: 23 jul. 2026; Portal da Transparência: 10 ago. 2026), não a do dia da redação.
