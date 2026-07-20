# Status da dissertação

Painel de acompanhamento. Detalhes teóricos e regras fixas estão no `CLAUDE.md` — aqui fica só o **andamento**.

**Título:** Políticas Públicas e Sustentabilidade Social: um estudo comparativo entre os custos do Bolsa Família e o investimento em Educação Integral no Estado de Rondônia (PPGPP/UNIR).

**Arquivo mestre:** os `.md` em `capitulos/` (decisão de 13/07/2026). Toda edição é feita neles; o `dissertacao_completa_cap2-5 (1).docx` fica como fonte histórica (não sincronizado automaticamente) e um `.docx` novo é gerado só na hora de entregar.

## Capítulos

| Cap. | Arquivo | Autoria | Situação |
|------|---------|---------|----------|
| 1 — Introdução | `capitulos/01-introducao.md` | João Pablo | 🟩 Escrito + revisado (20/07/2026); citações conferidas (`conferencia-paginas-cap1.md`) |
| 2 — Políticas Públicas e a Natureza do Estado | `capitulos/02-politicas-publicas-natureza-do-estado.md` | João Pablo | 🟨 Rascunho importado |
| 3 — Sustentabilidade Social: concepções em disputa | `capitulos/03-sustentabilidade-social.md` | João Pablo | 🟨 Rascunho importado |
| 4 — Bolsa Família e Educação Integral | `capitulos/04-bolsa-familia-educacao-integral.md` | João Pablo | 🟨 Rascunho importado |
| 5 — Percurso Metodológico | `capitulos/05-percurso-metodologico.md` | João Pablo | 🟩 Rascunho + revisado (estilo/parágrafos, 15/07/2026) |
| 6 — Resultados (mediações econômica/política/ideológica) | *(a criar)* | João Pablo | ⬜ Pendente — depende dos dados reais dos 52 municípios |
| 7 — Considerações Finais | *(a criar)* | João Pablo | ⬜ Pendente |
| — | `REFERENCIAS.md` | — | 🟨 ~48 entradas importadas |

## Pendências conhecidas (ver também `CLAUDE.md`)

- **Dados reais dos 52 municípios de RO** (custo Bolsa Família via CadÚnico/VIS Data; investimento PEI via SEDUC/Transparência-RO). Nunca usar dado simulado como real no Cap. 6.
- **Triangulação IPS × ISS** ainda não confirmada com o orientador.
- ~~**"Quadro Cintia"** (tabela comparativa de concepções de Estado) ainda não incorporado.~~ ✔ Incorporado em 15/07/2026 como **Quadro 1** no Cap. 2 (seção 2.1), adaptado aos três polos a partir de Silva (2023, p. 193, = Cintia Adélia da Silva) e Maciel (2022).
- Toda citação de página precisa ser conferida no PDF de `literatura/` (skill `citar-com-pagina`) — os rascunhos importados trazem páginas que valem reconferir.
- **Conferências feitas:** Cap. 1 (`conferencia-paginas-cap1.md`, 20/07/2026), Cap. 2 (`conferencia-paginas-cap2.md`), Cap. 4 (`conferencia-paginas-cap4.md`) e Cap. 5 (`conferencia-paginas-cap5.md`, 15/07/2026: Netto p.21→22 e Frigotto p.77→82 corrigidas). Falta conferir o **Cap. 3**.
- **Resolvido (Caps. 1 e 5, 20/07/2026):** a frase "quem ganha o quê, por quê e que diferença faz" era atribuída a Souza (2006, p. 26). É de **Laswell**, retomada por Souza no fólio **24** → passou a `(LASWELL, 1936 apud SOUZA, 2006, p. 24)` nos dois capítulos.
- **Resolvido (Cap. 5, 15/07/2026):** Maciel 2023 p.22-24 → reancorado em p.19 e frase reescrita (Maciel sustenta só a recusa das categorias a priori; "mediação" fica em Cury/Netto).
- **PDFs ausentes/sem OCR:** Cury 2000 (scan sem texto), Masson 2014, Minayo/Assis/Souza 2010 — impedem conferência de páginas no Cap. 5.
- **Ferramenta:** poppler/pdftotext saiu do PATH; conferência de PDF passou a usar **PyMuPDF (fitz)** via Python 3.12.

## Infra do projeto

- ✅ **poppler / pdftotext 25.07** instalado — skills extraem página dos PDFs e leitura de PDF habilitada.
- ✅ **git 2.55** instalado — repositório iniciado (branch `main`). PDFs ficam fora do versionamento (ver `.gitignore`); versiona-se o texto.
- ✅ **Acervo migrado do Zotero** — 118 PDFs importados para `literatura/` (total: 132 PDFs), nomeados no padrão `Autor - Ano - Título.pdf` a partir do banco `zotero.sqlite`. Zotero permanece intacto.
  - 8 arquivos ficaram como `[sem-metadados] <chave>.pdf` (anexos soltos no Zotero, sem item-pai) — renomear depois.
  - 11 itens do Zotero têm o PDF ausente no disco (não baixados/linked) — reimportar do Zotero se forem necessários.

## Fluxo (do CLAUDE.md)

Por trecho novo: (1) proponho estrutura → (2) você valida → (3) escrevo com citações já conferidas → (4) reviso (`revisar-texto`) antes de fechar. Não escrevo capítulo inteiro de uma vez.
