# Conferência de páginas — Capítulo 1 (Introdução)

Verificação das citações do Cap. 1 contra os PDFs de `literatura/`, conforme a skill `citar-com-pagina`. Método: extração do texto paginado com **PyMuPDF (fitz)**, localização do trecho e leitura do fólio impresso no cabeçalho da página (poppler/pdftotext não está mais no PATH).

**Legenda:** ✅ confere · 🔎 trecho confere mas página não verificável nesta edição · ⚠️ diverge (rever) · ⛔ sem PDF

| # | Citação | Veredito | Observação |
|---|---|---|---|
| I1 | Jannuzzi 2021, **p. 104** | ✅ confere | Herdada do Cap. 2 (C15), já conferida em 13/07/2026: descontinuidades e cortes orçamentários. |
| I2 | ~~Souza 2006, p. 26~~ → **Laswell 1936 apud Souza 2006, p. 24** | ✅ **corrigido em 20/07/2026** | Dupla correção. (a) **Página:** a frase está no fólio **24** (pág. 5 do PDF, cabeçalho "SOCIOLOGIAS 24"; offset fólio = pág. do PDF + 19, confirmado porque a pág. 7 do PDF = fólio 26, onde está a *outra* citação de Souza usada no Cap. 2). (b) **Autoria:** Souza não é a autora da formulação — ela escreve "A definição mais conhecida continua sendo a de Laswell, ou seja, decisões e análises sobre política pública implicam responder às seguintes questões: quem ganha o quê, por quê e que diferença faz". Passou a `(LASWELL, 1936 apud SOUZA, 2006, p. 24)`. Corrigido também no **Cap. 5, seção 5.3.2**, que trazia a mesma frase atribuída a Souza sem página. |
| I3 | Maciel 2013, **p. 74** | ✅ confere | Herdada do Cap. 2 (C12): duplo caráter da desigualdade do sistema educacional. |
| I4 | Netto 2011, **p. 22** | ✅ confere | Herdada do Cap. 5 (já corrigida de p. 21 → p. 22 em 15/07/2026): aparência/essência, estatuto da teoria em Marx. |
| I5 | Maciel 2023, **p. 19** | ✅ confere | Herdada do Cap. 5 (reancorada em 15/07/2026): recusa da construção de um sistema conceitual *a priori*. |
| I6 | Frigotto 2010, **p. 82** | ✅ confere | Herdada do Cap. 5 (corrigida de p. 77 → p. 82 em 15/07/2026). Redação afastada do verbatim na revisão de 20/07/2026, para não configurar citação direta sem aspas. |

## Observações

- Nenhuma citação nova (sem conferência prévia) foi introduzida no Cap. 1: todas reaproveitam páginas já verificadas nas conferências dos Caps. 2 e 5, exceto I2, conferida diretamente no PDF em 20/07/2026.
- **Referências:** pela NBR 6023, entra na lista apenas a obra consultada (SOUZA, 2006), já presente em `REFERENCIAS.md`. Se o PPGPP exigir a obra original do `apud`, incluir também LASWELL, H. D. *Politics: who gets what, when, how*. Cleveland: Meridian Books, 1936/1958 (dados extraídos das referências de Souza, 2006).
- Marcos legais citados (Lei nº 14.601/2023; LC estadual nº 1.214/2023) são referidos sem indicação de artigo, portanto não demandam conferência de página.
