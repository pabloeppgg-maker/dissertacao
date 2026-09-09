# Status da dissertação

Painel de acompanhamento. Detalhes teóricos e regras fixas estão no `CLAUDE.md` — aqui fica só o **andamento**.

**Título:** Políticas Públicas e Sustentabilidade Social: um estudo comparativo entre os custos do Bolsa Família e o investimento em Educação Integral no Estado de Rondônia (PPGPP/UNIR).

**Arquivo mestre:** os `.md` em `capitulos/` (decisão de 13/07/2026). Toda edição é feita neles; o `dissertacao_completa_cap2-5 (1).docx` fica como fonte histórica (não sincronizado automaticamente) e um `.docx` novo é gerado só na hora de entregar.

**.docx de conferência:** `dissertacao_para_conferencia_2026-09-08.docx` (raiz) — gerado por `python scripts/md2docx.py` a partir dos `.md` (pré-textuais + Caps. 1–6 + Referências). **Formatação atualizada em 02/09/2026 conforme o orientador:** Arial 12 no corpo, 11 na citação longa, 10 na nota de rodapé; margens 3 cm (superior/esquerda) e 2 cm (inferior/direita); numeração no canto superior direito a partir da parte textual, contada desde a folha de rosto. Sumário e listas de ilustrações/tabelas são **campos do Word**: abrir, Ctrl+A e F9 para preencher os números de página. **Sumário MANUAL desde 08/09/2026** (ele rejeitou o campo TOC: "não vai acertar nunca"), no formato do modelo que enviou (`Elementos Pré-textuais - Antônio Lemos Régis 2026.pdf`, p. 24): número na margem, título recuado com pontilhado, página à direita; primária e secundária em negrito, terciária sem. As páginas ficam em `scripts/paginas-sumario.json` e são reapuradas por **`python scripts/paginar_sumario.py`** (gera o .docx, abre no Word, repagina, mede e regera). **Rodar esse script sempre que o texto mudar de tamanho.** O F9 no Word passou a valer só para as listas de ilustrações e tabelas.

**Pasta de dados:** `dados pesquisa/` (criada em 23/07/2026) — dados reais dos 52 municípios de RO que destravam o Cap. 6. Nunca usar dado simulado como real.

- **Transferência de renda federal — presente (dados reais):** série consolidada em 3 fases: Bolsa Família (VIS Data 3/SAGI-MDS, download 15/05/2026) + Auxílio Brasil (base MDS, nov/2021–fev/2023).
  - `dados.xlsx` — base bruta BF, 13.156 obs. mensais, 52 municípios, jan/2004 a mai/2026 (nº de famílias, valor total, valor médio; janelas até out/2021 e a partir de mar/2023). Veio como CSV numa única coluna — precisa parse ao reusar.
  - `dados auxilio brasil.csv` — base Auxílio Brasil, 52 municípios, nov/2021–fev/2023 (preenche o vão de 2022, antes ausente). Encoding latin-1.
  - `resultados_bf/estatistica_descritiva_bf_ro.xlsx` — estatística descritiva em R (só BF; abas: Resumo Geral, Por Município [52], Série Temporal [253 meses], Por Ano, Concentração, CV Territorial).
  - `graficos_bf/` — 8 PNGs; o `08_serie_consolidada_valor_medio.png` (Gráfico 1 do Cap. 6) é o consolidado deflacionado BF+Auxílio Brasil, gerado em Python/matplotlib com paleta validada (skill dataviz).
  - **Série reconstruída em 08/09/2026 por `serie_bf_deflacionada.py`:** consolida as três fases por município e mês e deflaciona pelo IPCA a preços de dez/2025, a mesma base do PEI. Reproduz os números já publicados no Cap. 6, o que confere o caminho de cálculo. Saídas em `Dados pesquisa/`: `serie_bf_real_dez2025.csv`, `bf_tabela_sintese_anual.csv`, `bf_tabela_municipios.csv`, `bf_tabela_concentracao.csv`. Gráficos por `graficos_bf_cap6.py`.
  - **Armadilha corrigida (08/09/2026):** as duas bases grafam o apóstrofo de 7 municípios de formas diferentes (`ALTA FLORESTA DOESTE` no painel do BF, `ALTA FLORESTA D´OESTE` no do Auxílio Brasil). Sem uniformizar o nome, cada um vira **duas linhas** nos meses em que as bases se tocam (2021 e 2023) e a concentração medida nesses anos sai subestimada. O script agora aborta se algum ano não tiver 52 municípios.
  - **Achado novo — a concentração territorial cresce:** Porto Velho passa de 32,8% (2019) para 38,0% (2025) do valor real transferido; os 5 maiores, de 50,0% para 57,8%; os 10 maiores, de 63,3% para 70,9%. A elevação do benefício incidiu sobre uma base já concentrada, e a política ampliou a proteção sem redistribuí-la no território.
  - **Achado-chave:** a elevação real do benefício ocorreu entre jun–ago/2022 (piso R$600, ano eleitoral) já no Auxílio Brasil, não com o novo BF de 2023. Valor médio real/família: R$218 (2019) → R$452 méd. 2022 → R$733 (2024), em R$ dez/2025.
  - **Lacuna assumida (limite do estudo):** Auxílio Emergencial (abr/2020–out/2021) não coberto por nenhuma base; nesses meses o BF aparece residual (R$6–51) e subestima a transferência real.
- **Lado Educação Integral (PEI) — ✔ COLETADO E PROCESSADO (10/08/2026):** empenhos da UG 160001 (SEDUC) no Portal da Transparência/RO, exercícios 2019–2025, em `dados_empenho_seduc/` (7 CSV, ~415 MB, 1,13 mi de registros; separador `;`, **sem cabeçalho** — nomes em `nome_dos_campos.txt` —, decimal vírgula, **UTF-8**).
  - **O PEI não tem ação orçamentária própria em todo o período.** PA 2228 (2019) e PA 2371 (2020–2023) são quase exclusivos do programa; a partir de 2024 a rubrica própria desaparece e o gasto se dilui em ações genéricas. Sem a LOA/QDD, a identificação foi feita pelo histórico das notas.
  - **Validado por amostra estratificada de 260 registros** (`Dados pesquisa/amostra_julgada_pei.csv`): precisão 91,9% [IC95% 86,9–96,0]; furo medido no corpus 3,9%. A validação revelou que o filtro misturava **gasto próprio do programa** e **repasse ordinário** (PNAE/PEALE/PROAFI) a escolas que são EEEMTI. Regra de separação aferida em **96,3% de concordância por valor**.
  - **Achado central (série corrigida em 10/08/2026 — ver abaixo):** em R$ dez/2025, o gasto específico fica num patamar de R$ 9,90 a 13,98 mi entre 2019 e 2023 (máximo em 2022) e **cai a R$ 10,79 mi em 2024 e R$ 6,75 mi em 2025**, retração real de **47,1%** em relação a 2023; a participação no orçamento da SEDUC cai de 0,50% para **0,21%**. O repasse ordinário sobe de R$ 1,70 mi para R$ 10,69 mi e **passa a superar o gasto próprio** (61,3% do total em 2025, contra 14,7% em 2019). **O programa se amplia em escolas enquanto o investimento próprio encolhe**, e a inflexão se concentra nos dois exercícios seguintes à LC 1.214/2023.
  - **NÃO existe pico em 2021.** A primeira versão da série exibia um pico de R$ 24,52 mi em 2021 que era artefato de dois erros, ambos corrigidos: (a) `\bPNAE\b`/`\bPROAFI\b` não casavam com as siglas grudadas no texto do portal (`PNAE2021`, `FINANCEIROPROAFI`), e esses repasses ordinários vazavam para o núcleo — os padrões agora vão **sem `\b`**; (b) o PA do programa também abriga aquisições para a rede estadual inteira (mobiliário, microcomputadores, monitores para a área administrativa), atribuídas indevidamente ao PEI — **8 NE excluídas nominalmente** em `regra_pei.py`, após revisão um a um dos 58 empenhos de capital do núcleo. **Lição: não presumir que tudo no projeto-atividade do programa é gasto do programa.**
  - **Custeio federal em retirada:** 71,7% (2019) e 63,2% (2020) → 42,5% (2023) → 17,0% (2024) → 11,9% (2025). Em 2021–2022 o detalhamento da fonte vem zerado (omissão do dado, não ausência de recurso).
  - **Limite declarado no texto:** é custo orçamentariamente *identificável*, não custo total — a folha dos professores lotados nas EEEMTI não é separável.
  - Scripts: `identificar_gasto_pei.py`, `serie_pei_deflacionada.py`, `validacao_amostra_pei.py`, `validacao_calculo_pei.py`, `grafico_pei_composicao.py`, `nuvem_empenhos_seduc.py`. Saídas em `Dados pesquisa/serie_pei_real_dez2025.csv` e `graficos_pei/`.
  - **Armadilha técnica:** ler esses CSV com `usecols` **por índice** e renomear com `d.columns = USE` troca colunas de lugar (o pandas devolve na ordem do arquivo). Usar `usecols=USE` por nome. Checagem que pega o erro: a razão núcleo/SEDUC é idêntica no nominal e no deflacionado.

## Retorno do orientador (01/09/2026) — Prof. Dr. Antônio Carlos Maciel

Arquivos em `orientações/`: bilhete (`orientações professor maciel 01-09.txt`), texto revisado com alterações controladas (`dissertacao_para_conferencia_2026-08-10 (3).docx`) e o PDF da **ABNT 6023:2025**. Marcações extraídas por `python scripts/extrair_marcacoes_docx.py <arquivo>` (28 parágrafos com inserções/exclusões/destaques). **Ele revisou até a seção 5.4.3** e anotou "a partir daqui, ainda está por revisar" — o Cap. 6 ainda não foi visto. Avaliação geral: "no geral, está bom, mas o diabo está nos detalhes".

**Formatação — ✔ FEITO em 02/09/2026** (Arial 12/11/10, margens 3-2, pré-textuais montados; ver acima).

**Norma de citação — ✔ FEITO em 02/09/2026.** Sobrenome do autor na citação do texto passou à grafia da **NBR 10520:2023**: `(JANNUZZI, 2021, p. 104)` → `(Jannuzzi, 2021, p. 104)`. 32 citações convertidas nos Caps. 1 a 6 por `python scripts/padronizar_citacoes.py [--aplicar]` (sem `--aplicar` só mostra a prévia; o script preserva siglas via a lista `PRESERVAR` e só mexe em parênteses que contenham ano). **A lista de `REFERENCIAS.md` continua em CAIXA ALTA:** a Emenda 1:2025 da NBR 6023 que o orientador enviou não altera esse ponto — ela trata de periódicos, eventos, documentos jurídicos, sonoros/tridimensionais/eletrônicos e da tabela de abreviaturas, e todos os seus exemplos mantêm o sobrenome em caixa alta (`BAVARESCO, Agemir`; `JAMES, E. L.`).

**Edições de texto dele — ✔ APLICADAS nos `.md` em 02/09/2026.** Cap. 1: 1º § (educação integral "e, principalmente, a modalidade a ser implementada"; "apostas políticas de gestão"), "fundamentado no registro da eficiência fiscal", § novo dele sobre a escolha das duas políticas, "no mesmo período de 2019 a 2025", "alicerçada na legislação federal existente", "o Bolsa Família ou a Educação Integral?", "se configura", hipótese ("se apresenta como a política de maior potencial", "omnilateral politécnica", "nos médio e longo prazos"), "à jornada ampliada", "é, ela própria, objeto de crítica", "sete seções", § do Cap. 5/6/7 reescrito. Títulos: 2 → "As políticas públicas **sob** a natureza do Estado"; 2.2 → "e **Estado** neoliberal"; 3.4 → "reprodução social, emancipação e consciência de classe"; 4.1.2 → "da Lei nº 14.601/2023 e do Decreto nº 12.064/2024". As anotações dele que pedem trabalho novo ficaram como comentários `<!-- ORIENTADOR (01/09/2026): ... -->` nos `.md`, no ponto exato — o `md2docx.py` não os leva para o `.docx`. **Corrigido de passagem:** a LC 1.214 estava datada de 22/12/2023 no Cap. 4 (o correto, 21/12, já estava no Cap. 6).

**Três edições dele ficaram incompletas e precisam de confirmação:** (1) na hipótese, inseriu "Ao se formular tal hipótese, acrescenta-se ao problema da pesquisa a mediação entre duas políticas para" e não terminou a frase — está como comentário, fora do texto; (2) em 3.4 inseriu "consciência de classe" logo após "emancipação" sem apagar nada, e o título foi harmonizado como "reprodução social, emancipação e consciência de classe"; (3) no título do Cap. 2 inseriu "AS" e "SOB" sem apagar o "E", e ficou "As políticas públicas sob a natureza do Estado".

**Aprofundamentos de mérito pedidos:**
- **Cap. 1:** o problema precisa mostrar que as duas políticas, embora visem mitigar desigualdades, **não têm surtido efeito** — por que não e quais as alternativas, com base no diagnóstico dos gastos e no planejamento de médio e longo prazos. O § do Laswell "está solto"; precisar "qual período"; reordenar do § da tensão direto para o do Estado de Rondônia. Ele reescreveu a hipótese e vários trechos (aceitar no `.md`).
- **Cap. 2:** título → "As políticas públicas **sob** a natureza do Estado"; 2.2 → "Estado de bem-estar social e **Estado** neoliberal".
- **Cap. 3:** propõe **suprimir** a desmercadorização em 3.3 ("o welfare state nunca postulou isso") e quer discutir se ele "de fato existiu ou foi só uma proposta" — **decisão teórica, não aplicar sem conversar**; 3.4 passa a incluir *consciência de classe*. Ele mesmo vai buscar material para aprofundar o trecho de Maciel (2013).
- **Cap. 4 (o mais exigido) — ✔ ATENDIDO em 09/09/2026.** Os quatro pedidos foram feitos: abertura da seção 4.2; as três experiências pedagógicas apresentadas uma a uma em 4.2.1, antes da teoria; a educação integral politécnica em 4.2.3; e a historicização de Rondônia desde 2005 em 4.2.4. O 4.2 passou de quatro para cinco subseções. Fontes baixadas e páginas conferidas nos PDFs, uma a uma.
- **Geral:** "sete capítulos" → "sete seções"; atenção à grafia dos autores entre parênteses.
- **Resolve pendência antiga:** usar **Lasswell no original**, não `apud` Souza — alinhar Caps. 1 e 5 ao Cap. 6.

## Retorno do orientador (07/09/2026) — áudios de WhatsApp

14 áudios em `orientações/`, transcritos offline em `orientações/transcricao-audios-2026-09-07.md` por
`python scripts/transcrever_audios.py "orientações" --modelo small` (faster-whisper; nada sai da máquina).
Transcrição automática: conferir no áudio antes de citar como fala literal dele.

**✔ APLICADO em 08/09/2026:**
- **Sumário manual**, no formato do modelo dele, com as páginas apuradas no Word (ver a nota do `.docx` de conferência, acima).
- **Cap. 4 completo** (ver a linha do Cap. 4 na tabela abaixo). Restam apenas as duas pendências que dependem dele: o critério de substituição de "desenho" e a discussão das mediações política e ideológica.
- **Renumeração:** 5.4 → **6.1**, com cascata no Cap. 6 (6.1→6.2, 6.2→6.3, 6.3→6.4). Continuam sete seções.
  Remissões órfãs corrigidas nos Caps. 1, 5 e 6 (o "conforme anunciado no percurso metodológico" virou "na seção anterior").
- **Títulos:** 5.2 → "A abordagem histórico-crítica"; 5.3 → "Procedimentos técnicos de investigação" (a forma que ele
  ditou, não a do `.docx` do autor); Cap. 4 → "Trajetória e natureza institucional das políticas";
  6.1 → "Conceitos analíticos: as mediações".
- **Caixa alta:** subseção não vai em maiúscula ("o 4.1 está correto, o 5.1, 5.2, 5.3 estão errados"). Corrigidas as
  8 subseções dos Caps. 5 e 6. Só a seção primária (1, 2, 3...) fica em caixa alta.
- **"Categorias analíticas" → "conceitos analíticos"** também nas remissões dos Caps. 1, 5 e 6, por coerência com o título.
- **6.2.1 nomeia o programa:** ele notou que o título não dizia a que política se referia; virou "O custo da política
  federal de transferência de renda **pelo Bolsa Família** em Rondônia (2019–2025)".
- **Pré-textuais** completados a partir do `dissertacao_revisada_v3.docx` (edições do autor de 07/09, ver acima).

**⬜ PENDENTE dos mesmos áudios:**
- **Substituir o termo "desenho"** — "não é um termo apropriado para esse tipo de coisa, depois eu vou dizer porquê".
  Ele já deu a troca no título do Cap. 4 ("natureza institucional"), mas **não deu o critério geral**. A palavra
  permanece em 42 pontos (27 só no Cap. 6), entre eles os títulos 4.1.2, 4.3, 6.3.1 e 6.3.2. **Não mexer antes de ele explicar.**
- **Mediações política e ideológica:** ele quer discutir as duas antes de fechar.
- **Cap. 6 na qualificação:** indicar o conteúdo de cada item que não estiver escrito, em vez de escrevê-lo.

## Capítulos

| Cap. | Arquivo | Autoria | Situação |
|------|---------|---------|----------|
| — | `capitulos/00-pre-textuais.md` | João Pablo | 🟩 Resumo, **resumen** (espanhol) e abstract, mais lista de siglas. Capa, folha de rosto, folha de aprovação, listas e sumário são gerados pelo `md2docx.py`. **Completo em 08/09/2026:** área (Ciência Política), linha (Políticas públicas, indicadores e desigualdades sociais), banca com titulares e suplentes, logos UNIR e PPGPP na capa, e o texto passou a ir à banca como **qualificação** (não como defesa) |
| 1 — Introdução | `capitulos/01-introducao.md` | João Pablo | 🟩 Escrito + revisado (20/07/2026); citações conferidas (`conferencia-paginas-cap1.md`) |
| 2 — Políticas Públicas e a Natureza do Estado | `capitulos/02-politicas-publicas-natureza-do-estado.md` | João Pablo | 🟨 Rascunho importado |
| 3 — Sustentabilidade Social: concepções em disputa | `capitulos/03-sustentabilidade-social.md` | João Pablo | 🟨 Rascunho importado |
| 4 — Bolsa Família e Educação Integral | `capitulos/04-bolsa-familia-educacao-integral.md` | João Pablo | 🟩 **Reescrito em 08-09/09/2026** para atender aos quatro pedidos da revisão de 01/09. Estrutura de 4.2: 4.2.1 três experiências (Cavaliere 2010, Chagas 2023, Pacheco 2011, Guimarães e Souza 2018); 4.2.2 disputa conceitual, com a tipologia de quatro concepções de Cavaliere (2007) e Barcelos e Moll (2023); 4.2.3 politecnia (Saviani 2007, Nosella 2007, Moura, Lima Filho e Silva 2015); 4.2.4 do Projeto Burareiro ao PEI (Maciel et al. 2024); 4.2.5 e 4.3 reescritos para recolher o percurso. **Achado:** o conceito de sustentabilidade social, que organiza a dissertação, tem origem empírica no balanço do Burareiro (Maciel et al., 2024, p. 17). Título de 4.3 mudou para "duas políticas", evitando o termo "desenho" sem antecipar o critério dele |
| 5 — Percurso Metodológico | `capitulos/05-percurso-metodologico.md` | João Pablo | 🟩 Rascunho + revisado (15/07/2026). **Reorganizado em 08/09/2026** pelos áudios: ficou com quatro seções (5.1 Pressupostos; 5.2 A abordagem histórico-crítica; 5.3 Procedimentos técnicos de investigação; 5.4 Limites do estudo e questões éticas). O antigo 5.4 (mediações) foi para 6.1 |
| 6 — Resultados (mediações econômica/política/ideológica) | `capitulos/06-resultados.md` | João Pablo | 🟨 Em redação (23/07/2026): 6.1.1 (custo da transferência de renda, série consolidada BF+Auxílio Brasil, Gráfico 1), 6.2.1 (BF), 6.2.2 (PEI: PPP/ICE) e 6.3 (ideológica: BF=sobrevivência neoliberal/redistributivo; PEI=ideia contra-hegemônica capturada por desenho neoliberal) escritos. Citações diretas de Lowi (1972) e Lasswell (1984), sem apud. 6.2.2 e 6.3.2 corrigidos (23/07/2026) com as leis reais (LC 940/17, LC 1.214/23, Portaria 1.861/24): genealogia, PPP via art. 28, GIEI e jornada — [VERIFICAR NA LEI] resolvidos. **6.1.2 escrito em 10/08/2026** (investimento no PEI: fonte e validação do dado, Tabela 1, Gráfico 3, retração real de 71,7% desde 2021, retirada do custeio federal, desaparecimento da rubrica própria). **Renumerado em 08/09/2026** (áudios do orientador): o antigo 5.4 entrou como **6.1 Conceitos analíticos: as mediações** e tudo desceu um nível — a mediação econômica é 6.2, a política 6.3, a ideológica 6.4. Falta: **6.2.3** (confronto entre as duas políticas — desbloqueado, as duas séries estão em R$ dez/2025) e **6.5** (síntese). **Para a qualificação ele dispensou o Cap. 6 pronto:** basta indicar o que entra em cada item, mas 6.2.1 e 6.2.2 devem ter "bastante gráficos e tabelas". **6.2.1 ampliado em 08/09/2026:** Tabela 1 (síntese anual), Tabela 2 (concentração territorial), Gráfico 2 (decomposição indexada do crescimento) e Gráfico 3 (dez maiores municípios). O capítulo passou de 1 tabela e 3 gráficos para 3 tabelas e 5 gráficos, mais a Tabela 4 no Apêndice A com os 52 municípios |
| 7 — Considerações Finais | *(a criar)* | João Pablo | ⬜ Pendente |
| — | `REFERENCIAS.md` | — | 🟨 ~48 entradas importadas |
| — | `APENDICES.md` | João Pablo | 🟩 Apêndice A criado em 08/09/2026: Tabela 4 com os 52 municípios (famílias/mês e valor real em 2019 e 2025, variação e participação). Gerado a partir de `bf_tabela_municipios.csv` |

## Pendências conhecidas (ver também `CLAUDE.md`)

- **Dados reais dos 52 municípios de RO** — ✔ lado **Bolsa Família** coletado e processado (VIS Data 3, em `dados pesquisa/`); falta o lado **Educação Integral/PEI** (investimento via SEDUC/Transparência-RO). Nunca usar dado simulado como real no Cap. 6.
- **Triangulação IPS × ISS** ainda não confirmada com o orientador.
- ~~**"Quadro Cintia"** (tabela comparativa de concepções de Estado) ainda não incorporado.~~ ✔ Incorporado em 15/07/2026 como **Quadro 1** no Cap. 2 (seção 2.1), adaptado aos três polos a partir de Silva (2023, p. 193, = Cintia Adélia da Silva) e Maciel (2022).
- Toda citação de página precisa ser conferida no PDF de `literatura/` (skill `citar-com-pagina`) — os rascunhos importados trazem páginas que valem reconferir.
- **Transformismo (Cap. 6, 6.3.2) — sem citação formal (pendência, 23/07/2026):** o termo "transformismo" foi nomeado como categoria da tradição gramsciana (ancorado no marco de hegemonia do Cap. 2), **sem `(Autor, ano, p.)`**, porque nenhuma fonte do acervo conferida (Borja 2023, Martins 2021, Gramsci 1968/1982) traz o termo em página confirmável. **Para converter em citação formal:** adicionar a `/literatura/` uma fonte que desenvolva o conceito (ex.: Coutinho — está no referencial do CLAUDE.md mas sem PDF na literatura; ou uma edição dos *Cadernos do Cárcere* de Gramsci), conferir a página e ajustar o trecho.
- **PEI — continuidade de modelo CONFIRMADA (resolvido em 23/07/2026):** as leis foram adicionadas (`LC940 - COMPILADO.pdf`, `LC1214 - COMPILADO.pdf`) + Portaria `1861`. Genealogia acertada em 6.2.2: Escola do Novo Tempo (LC 940, de 10/04/2017, só Ensino Médio) → PEI institucionalizado/ampliado pela **LC 1.214, de 21/12/2023** (Fundamental Anos Finais + Médio; revoga a Lei 4.202/2017). Continuidade do modelo **confirmada na norma vigente**: a Portaria SEDUC 1.861/2024 mantém Projeto de Vida, Protagonismo, Estudo Orientado, Eletivas e Guias de Aprendizagem (assinaturas do modelo ICE/Escola da Escolha). PPP ancorada no **art. 28 da LC 1.214/2023** (parceria com organizações da sociedade civil; a lei não nomeia o ICE). Gratificação: GIEI (arts. 19-22), custeada pelo Estado (era federal em 2017), professor em regência R$ 900/mês; jornada 40h (art. 9º). Data da LC 1.214 corrigida (era 22, é 21/12/2023). **Pendências menores:** Portaria 2.038/2024 não está na pasta (só a 1.861, que é a substantiva); valores da GIEI por função nos Anexos I-V.
- **Conferências feitas:** Cap. 1 (`conferencia-paginas-cap1.md`, 20/07/2026), Cap. 2 (`conferencia-paginas-cap2.md`), Cap. 4 (`conferencia-paginas-cap4.md`) e Cap. 5 (`conferencia-paginas-cap5.md`, 15/07/2026: Netto p.21→22 e Frigotto p.77→82 corrigidas). Falta conferir o **Cap. 3**.
- **Resolvido (Caps. 1 e 5, 20/07/2026):** a frase "quem ganha o quê, por quê e que diferença faz" era atribuída a Souza (2006, p. 26). É de **Laswell**, retomada por Souza no fólio **24** → passou a `(LASWELL, 1936 apud SOUZA, 2006, p. 24)` nos dois capítulos.
- **Cap. 6 — citações diretas (23/07/2026, a pedido):** eliminado o `apud` de Lowi e Lasswell. **Lowi (1972, p. 300)** — tipologia (Table I); PDF do JSTOR baixado para `literatura/artigos citados/cap6-resultados/`. **Lasswell (1984)** — tradução UnB (sem página: é a tese titular da obra); sem PDF (só empréstimo/sebo). A cópia aberta de **Lowi 1964 estava incompleta** (scan pp. 687-691) e foi descartada. **Divergência a reconciliar:** Caps. 1 e 5 ainda usam `(LASWELL, 1936 apud SOUZA, 2006, p. 24)` — o usuário optou por mudar só o Cap. 6 por ora.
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
