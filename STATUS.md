# Status da dissertação

Painel de acompanhamento. Detalhes teóricos e regras fixas estão no `CLAUDE.md` — aqui fica só o **andamento**.

**Título:** Políticas Públicas e Sustentabilidade Social: um estudo comparativo entre os custos do Bolsa Família e o investimento em Educação Integral no Estado de Rondônia (PPGPP/UNIR).

**Arquivo mestre:** os `.md` em `capitulos/` (decisão de 13/07/2026). Toda edição é feita neles; o `dissertacao_completa_cap2-5 (1).docx` fica como fonte histórica (não sincronizado automaticamente) e um `.docx` novo é gerado só na hora de entregar.

**.docx de conferência:** `dissertacao_para_conferencia_2026-09-18.docx` (raiz; Tabela 5, Gráfico 9 e 6.2.2 refeitos com a classificação das fontes, ver 18/09 abaixo). **A banca recebeu a `2026-09-15-rev3.docx`** em 15/09 e é essa que ela avalia na qualificação de 23/09. Anterior: `dissertacao_para_conferencia_2026-09-15-rev3.docx` — gerado por `python scripts/md2docx.py` a partir dos `.md` (pré-textuais + Caps. 1–7 + Referências + Apêndice). **Formatação atualizada em 02/09/2026 conforme o orientador:** Arial 12 no corpo, 11 na citação longa, 10 na nota de rodapé; margens 3 cm (superior/esquerda) e 2 cm (inferior/direita); numeração no canto superior direito a partir da parte textual, contada desde a folha de rosto. **Sumário MANUAL desde 08/09/2026** (ele rejeitou o campo TOC: "não vai acertar nunca"), no formato do modelo que enviou (`Elementos Pré-textuais - Antônio Lemos Régis 2026.pdf`, p. 24): número na margem, título recuado com pontilhado, página à direita; primária e secundária em negrito, terciária sem. **Listas de quadros, gráficos e tabelas também MANUAIS e separadas por tipo desde 14/09/2026**, no formato das listas do modelo (pp. 10 e 19): rótulo na margem, título recuado com pontilhado, página à direita. As páginas de títulos e legendas ficam em `scripts/paginas-sumario.json` e são reapuradas por **`python scripts/paginar_sumario.py`** (gera o .docx, abre no Word, repagina, mede e regera). **Rodar esse script sempre que o texto mudar de tamanho.** Não resta campo nenhum a atualizar no Word (nada de F9).

**Retorno do orientador em 15/09/2026 (e-mail das 17:25, `orientações/dissertacao_v3_para rev (orientador 2026-09-15).docx`, editado sem controle de alterações; "Ajusta aí... e enviar ainda hoje") — ✔ aplicado no rev3:** (1) **sumário e listas em TABELAS de três colunas** (número | título com pontilhado | página), sem bordas, função `tabela_de_indice()` do `md2docx.py`; (2) **logos lado a lado no cabeçalho da seção da capa** (UNIR à esquerda, 4,47 × 1,46 cm; PPGPP à direita, 4,0 × 1,64 cm, medidas e posições do arquivo dele; as tabulações do estilo "Header" precisam ser anuladas para o 2º tab funcionar), capa com a linha **MESTRADO PROFISSIONAL** e "Porto Velho – Rondônia" em caixa baixa (capa e folha de rosto); (3) **resumo reescrito por ele** (premissa; "por três mediações:"; polos "a neoliberal, o do bem-estar social e a da contra-hegemonia"; "coleta de dados secundários"; sem a validação por amostra, a concentração e o IDEB; "resultados preliminares"; conclusão "embora concebido por uma visão progressista... distorcendo a sua origem contra-hegemônica"), espelhado no resumen e no abstract, com três lapsos de digitação corrigidos. **Lição de infra:** `Dispatch("Word.Application")` se conecta ao Word aberto do autor; todos os scripts passaram a `DispatchEx` (instância própria).

**Pré-textuais conferidos contra o modelo do orientador em 14/09/2026.** Já conforme: capa (logos, instituição, autor, título, local e ano em negrito), folha de rosto (natureza, área, linha, orientador), resumo/resumen/abstract, siglas, sumário. Ajustado nessa data: **folha de aprovação** no formato dele ("Conceito:", "Data de aprovação ___/___/___", cada membro como `Nome – UNIR (PPGPP)` com a função na linha de baixo: "Orientador e Presidente da banca", "Membro Titular", "Membro Suplente"); **listas separadas** (quadros, gráficos, tabelas; "figuras" só aparece se houver legenda "Figura"); **dedicatória, agradecimentos e epígrafe** têm seção própria em `00-pre-textuais.md` e só entram no .docx quando houver texto (hoje estão vazias, à espera do autor). Nome do membro interno grafado com acento como no modelo (Tomás Daniel Menéndez Rodríguez). **Não incluído, de propósito:** ficha catalográfica (o modelo não tem; é exigida no depósito final, não na qualificação).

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
  - **Achado central (série corrigida em 10/08/2026 — ver abaixo):** em R$ dez/2025, o gasto específico fica num patamar de R$ 9,88 a 13,98 mi entre 2019 e 2023 (máximo em 2022) e **cai a R$ 10,79 mi em 2024 e R$ 6,75 mi em 2025**, retração real de **47,1%** em relação a 2023; a participação no orçamento da SEDUC cai de 0,50% para **0,21%**. O repasse ordinário sobe de R$ 1,70 mi para R$ 10,69 mi e **passa a superar o gasto próprio** (61,3% do total em 2025, contra 14,7% em 2019). **O programa se amplia em escolas enquanto o investimento próprio encolhe**, e a inflexão se concentra nos dois exercícios seguintes à LC 1.214/2023.
  - **NÃO existe pico em 2021.** A primeira versão da série exibia um pico de R$ 24,52 mi em 2021 que era artefato de dois erros, ambos corrigidos: (a) `\bPNAE\b`/`\bPROAFI\b` não casavam com as siglas grudadas no texto do portal (`PNAE2021`, `FINANCEIROPROAFI`), e esses repasses ordinários vazavam para o núcleo — os padrões agora vão **sem `\b`**; (b) o PA do programa também abriga aquisições para a rede estadual inteira (mobiliário, microcomputadores, monitores para a área administrativa), atribuídas indevidamente ao PEI — **8 NE excluídas nominalmente** em `regra_pei.py`, após revisão um a um dos 58 empenhos de capital do núcleo. **Lição: não presumir que tudo no projeto-atividade do programa é gasto do programa.**
  - **Custeio federal em retirada:** 71,7% (2019) e 63,2% (2020) → 42,5% (2023) → 17,0% (2024) → 11,9% (2025). Em 2021–2022 o detalhamento da fonte vem zerado (omissão do dado, não ausência de recurso).
  - **Limite declarado no texto:** é custo orçamentariamente *identificável*, não custo total — a folha dos professores lotados nas EEEMTI não é separável.
  - Scripts: `identificar_gasto_pei.py`, `serie_pei_deflacionada.py`, `validacao_amostra_pei.py`, `validacao_calculo_pei.py`, `grafico_pei_composicao.py`, `nuvem_empenhos_seduc.py`. Saídas em `Dados pesquisa/serie_pei_real_dez2025.csv` e `graficos_pei/`.
  - **Armadilha corrigida em 14/09/2026 — data da nota em dois formatos.** Os arquivos de **2019 e 2020** trazem `dataNE` como `AAAA/MM/DD hh:mm:ss` e **não têm** o campo `Mes`; os de 2021–2025 trazem `DD/MM/AAAA`. Os scripts liam só o segundo formato, e 2019 e 2020 inteiros caíam no fallback (junho), deslocando a deflação em até 1%: NÚCLEO 2019 9,90 → **9,88** mi; 2020 11,70 → **11,58**; ESCOLA 2020 6,64 → **6,55**; participação 2020 0,57% → **0,58%**; federal 2019 9,68 → 9,66, 2020 11,56 → 11,44. Percentuais (97,8%, 98,8%, 94,3%, 98,3%, 0,50%) não mudaram. Leitura centralizada em **`regra_pei.competencia()`**, usada por `serie_pei_deflacionada.py`, `tabelas_pei_cap6.py`, `evidencia_pent_cap6.py` e `planilha_empenhos_ei.py`. Tabelas 4 e 5, texto de 6.2.2 e Gráficos 7, 8 e 9 regerados. Detectado ao montar a planilha de empenhos.
  - **Planilha analítica dos empenhos (14/09/2026):** `Dados pesquisa/empenhos_educacao_integral.xlsx`, gerada por `python planilha_empenhos_ei.py`. Uma linha por nota captada pela regra (1.756: NÚCLEO, ESCOLA e as EXCLUÍDAS, para auditoria), com valor nominal e real (fórmula), fonte e origem, palavra-chave (nome próprio / genérico / só PA), programa nomeado (critério da Tabela 7), natureza do objeto, **grau de confiabilidade do contexto** (Alta = nome próprio no histórico; Média = termo genérico ou só PA com termo correlato; Baixa = só PA) com justificativa por linha, e o julgamento manual da amostra de 260 quando existe. Aba Síntese com SUMIFS por exercício; aba Critérios com as regras. 86% do valor está em grau Alta; Baixa soma R$ 2,8 mi, concentrados em 2023.
  - **Figura 1 (14/09/2026):** nuvem de palavras só da educação integral, dois painéis (A gasto específico, B repasse ordinário), ponderada por valor empenhado, mesmo recorte da série. Gerada por `python nuvem_educacao_integral.py` → `graficos_pei/nuvem_historicos_educacao_integral.png`; inserida em 6.2.2 antes da Tabela 4, com parágrafo de leitura. A versão anterior (`nuvem_empenhos_seduc.py`, SEDUC inteira × programa, filtro pré-validação) fica só como histórico. Por ser a primeira "Figura", a Lista de figuras passou a existir nos pré-textuais.
  - **Dados de pagamento da gratificação (folha) — a receber da SEGEP após a qualificação.** Mencionado em três pontos: limite de 6.2.2 (custo identificável ≠ custo total), 5.4 (novo segundo limite; os demais renumerados) e indicação de 6.2.3 (o confronto será refeito com a folha). SEGEP entrou na lista de siglas. Quando o dado chegar: aferir a parcela do gasto específico que é folha e confrontar a série dos empenhos por fonte independente.
  - **✔ Fontes "sem detalhamento" RESOLVIDAS (18/09/2026, tarde).** PDFs em `literatura/normas-orcamentarias/`: **Lei 4.337/2018 (LDO 2019), art. 5º, §§ 8º-9º** (pdf p. 4-5) define o código antigo de 9 dígitos: 1º dígito = grupo (1 Tesouro corrente, 2 outras fontes corrente, 3 Tesouro anteriores, 6 outras fontes anteriores) + 2 dígitos de especificação (00 ordinários, 12 MDE, **18 FUNDEB**, **21 FNDE**, 23 outras transferências da União) + 6 de detalhamento. Logo **221000000 e 621000000 = FNDE (federal)** e **118000000 = FUNDEB, não FNDE** (erro da classificação anterior). **Portaria STN 710/2021 consolidada até a Portaria 1.701/2025** (baixada do Tesouro): Anexo I, 500 = não vinculados de impostos, **540 = FUNDEB impostos (não PDDE, que é 551)**, 569 = outras transferências do FNDE; Anexo II, Quadro 1 (1º dígito: 1 corrente, 2 anteriores) e Quadro 2 (CO 1001 = MDE). A **Portaria Conjunta SEPOG/COGES 26/2024 só institui a comissão** de padronização; não traz tabela (serve para datar a adoção). Mapa código → origem em **`Dados pesquisa/fontes_ro_mapa.csv`** (16 códigos, norma e página por linha); `tabelas_pei_cap6.py` agora lê o mapa, usa **três origens (Federal/FNDE, FUNDEB, Estadual)** e **aborta** se aparecer código fora do mapa. **Nova Tabela 5 (R$ dez/2025, federal %):** 2019 90,8 (FUNDEB 7,7); 2020 99,1; 2021 68,5 (FUNDEB 26,0); 2022 64,3 (estadual 35,7); 2023 62,9; 2024 31,4 (FUNDEB 11,8); 2025 31,7. Totais idênticos à Tabela 4. **Leitura nova:** a retirada federal começa em **2022** (tesouro/MDE assume R$ 4,99 mi da gratificação), antes da LC 1.214/2023; a série federal fica contínua. **A rev3 entregue à banca ainda traz 97,8% e a coluna indeterminada**: reescrever Tabela 5, Gráfico 9 (`grafico_pei_composicao.py`), os três parágrafos após o Gráfico 9 em 6.2.2 (trocar "limite do dado" por "como a origem foi decidida", com as normas), o resumo/resumen/abstract (97,8% → 90,8%), slide 12 e cartão de números; entradas de `REFERENCIAS.md` para a LDO e a Portaria STN pela skill `referencias-abnt`. **IPCA:** SIDRA 403 persistiu; `ipca_indice()` passou a cair no cache `Dados pesquisa/ipca_indice_dez2025.csv` (82 competências, derivado dos fatores da planilha analítica; falta jan/2019 e jan/2021, sem nota do núcleo) e regrava o cache quando a API voltar. Histórico do plano abaixo.
  - **Plano original (18/09/2026, manhã).** Diagnóstico pela planilha analítica: os R$ 17,9 mi indeterminados de 2021–2022 são quase só **221000000** (5,87 + 5,05 mi) e **621000000** (2,98 + 3,94 mi), gratificação do PENT no PA 2371; em 2019–2020 a mesma gratificação corria por **221101087/621101087** (mesma fonte, com detalhamento), já classificados como federais. Em 2024, **1540001030** (1,28 mi, mobiliário/conectividade, PAs 4036/4041/4045/4049) é código da classificação nacional (Portaria STN/SOF 710/2021), em que 1540 = transferências do FNDE pelo PDDE, canal do ETI federal. **O autor vai incluir a LDO 2019 (anexo de fontes: 100, 112, 118, 221, 621) e a Portaria SEPOG de 2023 sobre a padronização das fontes (de-para e códigos 1500/1001, 1540, 1569, 2569).** Cenário se confirmado: federal 2021 = 94,5%, 2022 = 64,3%, 2024 = 43,2%; a coluna indeterminada desaparece e a retirada federal passa a datar de 2022 (tesouro/fonte 112 assume R$ 4,99 mi da gratificação), antes da LC 1.214/2023. Quando os PDFs chegarem a `literatura/`: (a) mapa código → origem com norma e fólio; (b) `origem()` de `tabelas_pei_cap6.py` lê o mapa; (c) regerar Tabela 5 e Gráfico 9, reescrever a nota e o parágrafo da retirada federal em 6.2.2; (d) referências pela skill `referencias-abnt`. Obs.: `ipca_indice()` dos scripts recebeu HTTP 403 do SIDRA em 18/09/2026; se persistir, guardar o IPCA em CSV local.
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

**✔ APLICADO em 11/09/2026 (preparação para a qualificação de 23/09):**
- **Gráficos e tabelas da 6.2** ("os 6.1.1 e 6.1.2 têm que ter bastante gráficos e tabelas"): três gráficos novos gerados por `python graficos_cap6_qualificacao.py` a partir das tabelas já publicadas, sem número novo: **Gráfico 1** (volume real anual e famílias, dois painéis; `graficos_bf/11_volume_anual_e_familias.png`), **Gráfico 4** (série da concentração: Porto Velho, 5 e 10 maiores; `graficos_bf/12_concentracao_serie.png`) e **Gráfico 8** (gasto específico do PEI / total da SEDUC, com marca da LC 1.214/2023; `graficos_pei/participacao_pei_seduc.png`). A 6.2 ficou com **9 gráficos e 5 tabelas**. Os demais gráficos foram renumerados (antigos 1→2, 2→3, 3→5, 4→6, 5→7, 6→9) e as 13 remissões do texto acompanharam.
- **Duas remissões erradas corrigidas** no Cap. 6 (numeração anterior à inclusão do lado BF): a dispersão era citada como "Gráfico 2" e a leitura ampla do PEI como "Tabela 1 e Gráfico 3"; agora Gráfico 6 e "Tabela 3 e Gráfico 7".
- **Indicação dos itens pendentes do Cap. 6**, em texto visível (não mais em comentário), como ele pediu para a qualificação: **6.2.3** (confronto econômico BF × PEI: tabela comparativa e gráfico em índice), **6.5** (articulação das mediações) e **Cap. 7** (`capitulos/07-consideracoes-finais.md`, novo, já incluído no `md2docx.py` e no sumário). Cada um tem um parágrafo dizendo o que entrará ali, com a marca "a ser desenvolvida após a qualificação".
- **Cap. 5:** delimitação do conceito de retorno social inserida logo após o problema (item 1 do `orientações/Plano operacional de revisão da dissertação.md`; os demais itens do plano ficaram para depois da qualificação ou para decisão dele, ver o parecer de 11/09).
- **Conferido no `.docx` gerado:** Arial 12/11/10, margens 3-3-2-2, 11 imagens, 8 tabelas, subseções em caixa baixa, sumário manual repaginado (48 títulos).

**✔ ACHADO NOVO em 11/09/2026 — a continuidade nominal Novo Tempo → PEI (`evidencia_pent_cap6.py`):**
- A LC 1.214/2023 cria, no **art. 19**, a **GIEI** (Gratificação de Incentivo Educacional Integral). Essa sigla **não aparece em nenhum histórico de empenho** da UG 160001 em todo o recorte 2019–2025.
- O que a SEDUC continua empenhando, mês a mês, é a gratificação do programa anterior: *"Gratificação do PENT, Programa Escola do Novo Tempo"*, **até a competência de outubro de 2025** (2025NE011100).
- Peso no gasto específico (R$ dez/2025, mesma rotina de `serie_pei_deflacionada.py`, reproduz a coluna do núcleo da Tabela 3): **94,3% (2019), 98,3% (2020), 96,6% (2021), 83,2% (2022), 65,4% (2023), 90,0% (2024), 86,1% (2025)**. Notas distintas: 36 em 2024, 16 em 2025. PA migra de 2371 (100% até 2023) para 4039 (98,4% em 2025).
- **Reuso literal de texto legal:** 10,7% das janelas de 12 palavras da LC 1.214/2023 aparecem na LC 940/2017, em 45 trechos contínuos. Os maiores: 76 palavras (art. 14 → art. 17, seleção de gestores), 67 e 55 (art. 4º → art. 11, **artigo de definições**), 43 e 29 (art. 8º → art. 8º).
- **A LC 940/2017 nunca foi revogada.** O art. 33 da LC 1.214/2023 revoga apenas a **Lei nº 4.202/2017**. A lei de 2023 também não menciona o Novo Tempo em nenhum dispositivo, e nem ela, nem a LC 940, nem a Portaria 1.861/2024 nomeiam o ICE ou a Escola da Escolha.
- **Limite da bibliografia:** Musiau (2025) fecha em 2022 e **não alcança o PEI**; Carvalho (2018) é anterior. Nenhuma fonte do acervo documenta a passagem Novo Tempo → PEI. A filiação é **demonstração própria da dissertação**, e 4.2.4 foi reancorado nesse sentido (antes atribuía a afirmação a `(Musiau, 2025)` sem página).
- Escrito em 6.2.2 (4 parágrafos, no padrão dado → magnitude → interpretação → limite) e ajustado em 4.2.4. Saída em `Dados pesquisa/pei_continuidade_pent.csv`.

**⬜ PENDENTE dos mesmos áudios:**
- **Substituir o termo "desenho"** — "não é um termo apropriado para esse tipo de coisa, depois eu vou dizer porquê".
  Ele já deu a troca no título do Cap. 4 ("natureza institucional"), mas **não deu o critério geral**. A palavra
  permanece em 42 pontos (27 só no Cap. 6), entre eles os títulos 4.1.2, 4.3, 6.3.1 e 6.3.2. **Não mexer antes de ele explicar.**
- **Mediações política e ideológica:** ele quer discutir as duas antes de fechar.
- ~~**Cap. 6 na qualificação:** indicar o conteúdo de cada item que não estiver escrito, em vez de escrevê-lo.~~ ✔ feito em 11/09/2026 (6.2.3, 6.5 e Cap. 7).

## ⚠️ Resposta da Gerência de Educação Integral (SEDUC/GEI) — 11/09/2026

Em `Dados pesquisa/dados_educao_integral_seduc/`: PDF da thread do Gmail (resposta de Ivone Neta, GEI) e 4 anexos
(`RESUMO EDUCAÇÃO INTEGRAL.pdf`, `IINFORMAÇÕES EDUCAÇÃO INTEGRAL RO.docx`, `SAERO 2025 PEI.xlsx`,
`PENT-GRÁFICOS IDEB (2017-2023) E SAERO (2023-2024-2025)).xlsx`). Atende os itens 2, 3 e 6 do pedido via LAI;
itens 1 (orçamento), 4 (RH) e 5 (indicadores) ficaram "aguardando devolutiva do setor".

**O documento DESMENTE a premissa de sucessão adotada nos Caps. 4 e 6.** PENT e PEI **não** são o mesmo programa
renomeado: são **dois programas que coexistem** sob a mesma Gerência.

- **PENT** (Programa Escola do Novo Tempo, LC 940/2017): **Ensino Médio** em tempo integral. **Continua vigente e em operação.**
- **PEI** (LC 1.214/2023): **Ensino Fundamental 6º ao 9º + Ensino Médio**.
- **Projeto Guaporé** (Lei nº 4.202/2017): Educação Integral no **Ensino Fundamental 6º-9º**. **É esta a lei que a LC 1.214/2023 revogou** (art. 33), e não a do Novo Tempo. Carvalho (2018) já tratava do Guaporé (criado por volta de 2012/2013).
- **ETI** (Lei federal nº 14.640/2023): programa federal de fomento, ao qual RO aderiu em 2023.
- **Rede atual: 20 escolas, 5.407 estudantes.** 7 só PEI; 5 mistas (EF-PEI + EM-PENT); 8 só PENT. Lista com código INEP nas tabelas do `.docx`.

**Consequência para o Cap. 6 (a resolver antes da versão final).** O dicionário de `regra_pei.py` trata `NOVO TEMPO|PENT`
como marcador do PEI. Medido em R$ dez/2025, o que a Tabela 3 chama de "gasto específico do PEI" é, por histórico:

| Ano | PENT/Novo Tempo | PEI explícito | sem nome de programa |
|---|---|---|---|
| 2019 | 94,3% | 0,0% | 4,6% |
| 2020 | 98,3% | 0,0% | 1,4% |
| 2021 | 96,6% | 0,0% | 3,3% |
| 2022 | 83,2% | 0,0% | 16,8% |
| 2023 | 65,4% | 0,7% | 33,9% |
| 2024 | 90,0% | 1,5% | 8,5% |
| 2025 | 86,1% | 0,9% | 12,8% |

Ou seja, **a série é predominantemente PENT (Ensino Médio), não PEI**. A retração de 47,1% desde 2023 é, em sua maior
parte, retração do **PENT**. Duas saídas possíveis, a decidir com o orientador: (a) manter as duas no agregado e
**renomear** a série para "educação integral em tempo integral (PENT e PEI)", o que é coerente com o objeto declarado
da dissertação; ou (b) tentar separar, o que o dado publicado **não permite**, já que o PEI é nomeado em menos de 2%
do valor em qualquer exercício.

**✔ APLICADO em 11/09/2026 — segmentação exposta, política tratada como uma só.** Decisão adotada: os dois
programas são **momentos de uma única política estadual de educação integral**, porque é assim que a SEDUC os
administra e porque o orçamento não os separa; a **segmentação fica visível** onde o dado permite.

- **Cap. 4 (4.2.4) reescrito:** genealogia em **dois trilhos**. Ensino Médio → LC 940/2017 (PENT, **ainda vigente**);
  Ensino Fundamental → Lei 4.202/2017 (Projeto Guaporé, **criado em 2012**, revogado em 2023). A LC 1.214/2023
  intervém só no segundo trilho e cria sobreposição no Ensino Médio. Acrescentados a declaração da GEI (20 escolas,
  5.407 estudantes, 13 municípios) e o declínio do Guaporé (20 escolas em 2013 → 9 em 2017, queda de 78% nas
  matrículas, Carvalho, 2018, p. 101). **Citação corrigida:** Carvalho p. 15 → **p. 14** (o fólio impresso é o índice do arquivo menos 1).
- **Cap. 6 (6.2.2):** título passa a "O investimento **na política estadual de educação integral**". Nova abertura
  apresenta os dois programas e a **Tabela 3 (rede por programa)**. Todos os rótulos de medida convertidos de
  "Programa de Educação Integral/PEI" para "política estadual de educação integral" (12 legendas, textos
  alternativos e trechos de corpo).
- **Nova Tabela 7:** gasto específico segundo o programa nomeado na nota. O fecho da subseção foi reescrito: sai a
  leitura de "reinstitucionalização sob nova denominação" e a hipótese de "inércia administrativa" (ambas erradas);
  entra a explicação correta, de que **o programa de 2017 não foi extinto**. Mantido o parágrafo de limite.
- **Renumeração:** Tabela 3→4, 4→5, 5→6 no Cap. 6; Apêndice 6→**8**. Série final: Tabelas 1–7 no Cap. 6, Tabela 8 no Apêndice; Gráficos 1–9.
- **6.3.2 (mediação política)** corrigido: a LC 1.214/2023 não renomeou o programa de 2017; revogou a lei do Guaporé.
- **`regra_pei.py`:** docstring agora declara que a regra capta **os dois programas** e que **não serve como medida do PEI isolado**.
- **`REFERENCIAS.md`:** entrada da resposta da GEI/SEDUC (11 set. 2026, via LAI).
**✔ IDEB e SAERO conferidos e incorporados em 11/09/2026 (`indicadores_educacionais_cap6.py`).** Entraram em
**6.4.2**, como crítica imanente: a LC 1.214/2023 declara no art. 1º que o programa visa "elevação dos índices de
desempenho", então o texto pergunta o que a política realiza **segundo o critério que ela mesma escolheu**. Assim o
dado fica subordinado à mediação ideológica, e não vira avaliação de impacto.

- **Tabela 8 — IDEB do Ensino Médio (PENT), 2017–2023.** Base comparável de 9 escolas: 4,56 → 4,97 → 4,88. O ganho está na fase inicial; de 2019 a 2023 **5 das 9 recuam**.
- **Tabela 9 e Gráfico 10 — SAERO do Ensino Médio, 2023–2025** (12 escolas comparáveis). Português 268,2 → 278,2 → 269,9 (ganha 10 em 2024, perde 8 em 2025). Matemática 265,9 → 263,9 → 265,8, praticamente parada. **Abaixo do básico em Matemática entre 40% e 44% nos três anos.**
- **Tabela 10 — SAERO do 9º ano (PEI), 2025**, o lado do Ensino Fundamental: 12 escolas, 582 avaliados. Português 244,7 e Matemática 245,8, contra **234 da rede estadual** nas duas áreas. Superam a rede, mas **nenhuma das 12 alcança o padrão proficiente** e duas ficam abaixo do básico em Matemática.

**Três armadilhas do dado bruto, tratadas no script:** (1) no IDEB o **0 não é nota, é ausência de divulgação** (em
2021 não houve índice para 7 das 13 escolas); (2) em "Avaliados(%)" do SAERO as **unidades vêm misturadas** (0,93 e
85 no mesmo campo); (3) a lista de escolas do IDEB é **histórica**, inclui Marechal Rondon/Vilhena (saiu do
programa) e não inclui Lydia Johnson de Macedo/Porto Velho (entrou depois).

**Conferência externa:** o IDEB 2023 de **5,8** da EEEMTI Professor Alejandro Yague Mayor (Ji-Paraná), o maior da
série, confere com o divulgado publicamente. As demais escolas não puderam ser conferidas uma a uma (o QEdu
responde 403 a acesso automatizado) — **vale conferir as notas baixas manualmente antes da versão final.**

**Renumeração:** Tabelas 8, 9 e 10 novas no Cap. 6; Apêndice passou a **Tabela 11**. Série: Tabelas 1–10 no Cap. 6,
Tabela 11 no Apêndice; Gráficos 1–10; Figura 1 (14/09/2026).
**Link não aberto:** o `.docx` traz uma URL do Google Drive da GEI (item 5). Veio por e-mail e **não foi acessada** —
confirmar com o autor antes de baixar qualquer coisa de lá.

## ⚠️ Evidência sobre a lógica privada no PEI atual (apurado em 11/09/2026)

Pergunta: há evidência de que o **PEI de 2023** opera sob lógica privada? Resposta apurada: **para a fase de
implantação sim, para o presente não.**

**O que está documentado:**
- Adesão ao Modelo Escola da Escolha decidida em reunião de 22/11/2016 com ICE e Instituto Sonho Grande (Musiau, 2025, p. 90).
- **Dois empenhos de 2020** (PA 2371, o do programa) nomeiam o modelo: `2020NE00275` (R$ 76.324,51, hospedagem/alimentação/espaços) e `2020NE00270` (R$ 21.503,69, passagens), ambos para a **"Formação Introdutória — Modelo Escola da Escolha"** do Programa Escola do Novo Tempo. Total R$ 97,8 mil nominais. **Esta é a única evidência orçamentária direta em todo o recorte.**
- A Portaria SEDUC 1.861/2024 mantém os componentes-assinatura do modelo: Projeto de Vida (11 menções), Protagonismo (15), Tutoria (4), Eletivas (6), Estudo Orientado, Guias de Aprendizagem, Acolhimento, Nivelamento.

**O que NÃO existe:**
- **Nenhum empenho de 2021 a 2025** nomeia Escola da Escolha, ICE, Corresponsabilidade, Sonho Grande, Natura ou Lemann. Verificado sobre 1,13 mi de registros (os 615 "instituto" são escolas e institutos de previdência; "Natura" casava com "flores naturais").
- A **LC 1.214/2023 art. 28 apenas AUTORIZA** ("poderá se servir") parceria com "organizações da sociedade civil", sem nomear ninguém e sem provar que exista contrato.
- A **resposta da GEI de 2026 não menciona nenhum parceiro privado** (zero ocorrências de ICE, Escola da Escolha, Sonho Grande, instituto, privado, sociedade civil). A única "parceria" citada é com a política **federal** (ETI).

**Consequência, já aplicada ao texto:** a tese deixa de ser "um ente privado opera o PEI" e passa a ser a mais forte e
defensável: **o modelo foi internalizado**. Os componentes migraram para a norma estadual, são executados por
servidores e custeados pelo tesouro, e o formulador deixou de ser necessário. Isso aproxima o argumento do
transformismo gramsciano melhor do que a tese da operação privada.

## ✔ Suavização do grau de certeza (11/09/2026)

Aplicado o critério do plano operacional (dado afirmativo, interpretação hedged), em 8 passagens do Cap. 6:
- **6.3.2:** "no PEI um ente privado participa da concepção pedagógica" → "a educação integral rondoniense incorporou [...] um modelo elaborado fora do aparelho estatal", mais três parágrafos novos com a evidência de 2020 e seu limite.
- **6.4.2, item 5 do plano operacional (feito):** "foi capturada por um desenho neoliberal" → "o conjunto das evidências permite compreender [...] como uma ideia contra-hegemônica reconfigurada por uma racionalidade neoliberal". **A categoria foi mantida, o grau de certeza baixou.**
- **Indicadores:** saem os verbos causais. "a política não produziu a elevação" → "os índices não apresentaram elevação sustentada"; "a jornada ampliada produz diferença" → "as escolas apresentam resultados superiores"; "não tinha como sustentar" → "encontra dificuldade para sustentar"; "Esse resultado não surpreende [...] e a reforça" → "é compatível com a leitura [...] ainda que não a demonstre".

## ✔ Varredura de afirmações fortes demais (11/09/2026)

Varredura dos 7 capítulos por verbo causal, marcador de certeza, quantificador absoluto e afirmação de identidade.
A maioria dos achados é **legítima**: quantificadores que descrevem dado ("em nenhum exercício o gasto alcançou
0,6%", "nenhuma das doze alcança o padrão proficiente") e verbos atribuídos a autores citados.

**✔ Corrigido (6 passagens):**
- **Cap. 6:** "A leitura da tabela é **inequívoca**" → "é direta".
- **Cap. 6:** o Bolsa Família "**produziu** efeito materialmente redistributivo" → "**tem alcance** materialmente redistributivo, no sentido estrito de que...". Era assimetria: o lado da educação já fora suavizado e este não.
- **Cap. 6:** "A forma institucional da educação integral **materializa** o polo neoliberal" → "**aproxima-se** do polo neoliberal". Estava mais forte que a própria conclusão da seção, já suavizada.
- **Cap. 3:** "A literatura especializada **demonstra** que..." → "**sustenta** que...".
- **Cap. 2:** "o quadro **evidencia que**" → "permite compreender"; "Essa dinâmica **confirma que**" → "é coerente com a tese de que".

**⬜ DOIS PONTOS QUE SÃO DECISÃO DO AUTOR, não apliquei:**

1. **Cap. 2, § da austeridade — possível economicismo.** O texto encadeia "a base material [...] **exige** que o
   Estado atue como gestor da austeridade. Assim, a superestrutura política **impõe** medidas de contenção". É
   determinação direta da base sobre a superestrutura, e **Gramsci, Poulantzas e Jessop, que são o referencial do
   projeto, recusam exatamente isso** (autonomia relativa do Estado). Não é questão de suavizar: é escolha teórica.
   Sugestão, se concordar: trocar "exige/impõe" por formulação que preserve a mediação política, algo como "pressiona
   o Estado a" e "tem prevalecido, na correlação de forças, a opção por".

2. **Cap. 3, § de Maciel (2013) — citações sem página.** O parágrafo atribui a Maciel a demonstração do duplo caráter
   da desigualdade educacional, mas as afirmações seguintes (concentração de pós-graduação, desempenho em exames
   nacionais) vêm **sem página**, e o **Cap. 3 é o único que nunca passou por conferência de páginas**. Precisa da
   skill `citar-com-pagina` antes da versão final.

**Nota:** a afirmação genérica "A literatura especializada sustenta..." (Cap. 3) continua **sem nenhuma citação**.
Suavizei o verbo, mas ela precisa de fonte ou de supressão.

**Enviado ao orientador em 15/09/2026** (maciel_ac@hotmail.com, conversa "Dissertação João Pablo"): rev2 às 10:45 e, após o retorno dele das 13:25, o **rev3 às 14:23** (arquivo salvo pelo autor às 14:15, com seus ajustes de formatação).

## Qualificação — 23/09/2026 (materiais em `qualificacao/`, criados em 18/09/2026)

- `apresentacao-qualificacao-2026-09-23.pptx` — 18 slides, 20 min, notas do apresentador em cada slide. Gerado por `node qualificacao/build/gerar_apresentacao.js` (pptxgenjs instalado localmente em `qualificacao/build/`); conferência visual por `python qualificacao/build/exportar_slides.py` (PowerPoint via `DispatchEx`, PNG em `slides_png/`). Usa Gráficos 2 e 8 e Tabelas 1, 3, 4 e 7 da dissertação, mesma numeração. Bresser-Pereira foi retirado do Quadro 1 no slide (ver ponto de risco 7).
- `apresentacao-estrutura.md` — roteiro slide a slide com tempo e fonte no texto (validado pelo autor: 20 min, .pptx, fecho com resposta provisória).
- `roteiro-de-estudo.md` — plano de 5 dias (18 a 22/09), cartão de números, mapa de autores por polo, limites na ordem, erratas reconhecidas, cronograma pós-qualificação.
- `pontos-de-risco-banca.md` — 13 temas em que a banca pode apertar, com pergunta provável, quem tende a levantar e linha de resposta. Os seis graves: assimetria de escala; validade da série da educação integral (classificador, folha, retração de 47,1%); PENT × PEI (Caps. 1 e 5 ainda nomeiam o PEI como política única); hipótese × resultado; "onde está a dialética"; causalidade nos indicadores.
- **`qualificacao/leituras/`** (18/09/2026, fora do git): uma pasta por dia do roteiro (Dia 1 a Dia 5), cada uma com `00 - LEIA-ME.docx` (trecho do roteiro + itens de risco do dia + lista de arquivos), os capítulos em `.docx` gerados por pandoc a partir dos `.md`, cópias renomeadas dos PDFs do acervo com as páginas a reler no nome, os 11 gráficos/figura da seção 6, a planilha de empenhos, a apresentação e a rev3. 168 MB. Regerar com `python qualificacao/build/montar_leituras.py` (apaga e recria a pasta).
- **Perfis da banca levantados em 18/09/2026** (`buscador-artigos`; seção "Perfil da banca" em `pontos-de-risco-banca.md`): Menéndez é matemático (índices e indicadores, estatística); Piolli publicou, com Mauro Sala, sobre a reforma do Ensino Médio paulista e suas interfaces com o PEI-SP (*Crítica Educativa*, 2019; *EccoS*, 2022) — **o artigo de 2018 sobre trabalho docente no PEI-SP que o subagente lhe atribuiu é de Viviane Cristina Dias**, conferido no PDF; **Jacomeli é coautora do orientador** em "Fundamentos da educação integral politécnica" (*Educação & Sociedade*, 2017), artigo **não citado** na dissertação apesar de a hipótese falar em "formação omnilateral politécnica"; Tourinho (Serviço Social/Psicologia Social, ex-reitora) com produção não localizada, conferir Lattes manualmente. **Seis PDFs baixados em 18/09/2026 para `literatura/banca-qualificacao/`** (Maciel, Jacomeli e Brasileiro 2017; Jacomeli, Barão e Gonçalves 2017 e 2018; Piolli e Sala 2019 e 2022; Dias 2018), primeira página conferida; a citar na versão final (4.2.3, hipótese, 4.2.2/6.3.2) e a entrar em `REFERENCIAS.md` pela skill `referencias-abnt`. Roteiro e pontos de risco também em `.docx` (pandoc, modelo `abnt-reference.docx`); regenerar com `pandoc X.md -o X.docx --from gfm --reference-doc=../abnt-reference.docx --toc --toc-depth=2 -M toc-title=Sumário` a partir de `qualificacao/`.
- **Erratas a reconhecer na banca / corrigir na versão final:** "Laswell" → Lasswell (Caps. 1 e 5); Lasswell apud Souza → original; Bresser-Pereira como expoente neoliberal no Quadro 1; formulação determinista no § da austeridade (Cap. 2); conferência de páginas do Cap. 3; Portaria 2.038/2024 citada em 5.3.1 sem referência; harmonizar Caps. 1 e 5 com a política de dois programas.

## Pós-qualificação — versão `qualificacao/versao-2026-10-28/` (28/10/2026)

Apontamentos da banca acompanhados em `qualificacao/apontamentos-banca.md`. A proposta do bloco 4 (mediação ideológica, `qualificacao/proposta-bloco4-mediacao-ideologica.md`, 27/10) foi aplicada numa **versão separada**: cópia de `capitulos/`, `REFERENCIAS.md` e `APENDICES.md` em `qualificacao/versao-2026-10-28/`, com `LEIA-ME.md` próprio. **Levada à raiz em 28/10/2026**, a pedido do autor: `capitulos/06-resultados.md` e `REFERENCIAS.md` substituídos, os demais arquivos já eram idênticos. Os originais da raiz (de 25/09) estão guardados em `qualificacao/versao-2026-10-28/_raiz-anterior-2026-09-25/`. O orientador ainda não viu os trechos novos.

**Escrito (só em `06-resultados.md` da versão):**
- **6.3.2:** a Portaria 1.861/2024 regula o trabalho docente pelo modelo. Entram a avaliação pela TGE (p. 13) e a exclusão por "não adaptação ao modelo" (p. 14). A TGE é atribuída ao ICE, inspirada na "mensagem educativa de Norberto Odebrecht" (ICE, 2016 apud Musiau, 2025, p. 126). Analogia com a intensificação do trabalho docente no IAS (Silva; Jacomini, 2018, p. 935).
- **6.4.1:** Castel, via resenha de Ferreira (2007), situado no polo do Estado de bem-estar. O Bolsa Família passa a ser lido como "terreno ambíguo" (E15, E25).
- **6.4.2:** leitura da Portaria. Entram as definições de Projeto de Vida e Protagonismo (art. 3º), o peso na matriz (240 aulas contra 120 de Filosofia, Sociologia ou História) e a avaliação por "comportamentos observáveis" (art. 26). O léxico do ICE é rastreado em Musiau (p. 62), Lopes (p. 8) e Braggio e Silva (p. 13); a genealogia dos quatro pilares segue até Gomes da Costa e o IAS (Demogalski e Silva, p. 15). Também entram o consenso codificado em portaria (Estado ampliado da seção 2.3 com Borja e Silva e Jacomini, p. 931), o efeito sobre a desigualdade e o encontro das duas políticas no mesmo estudante ("complementaridade contraditória", a retomar em 6.5). Fecha com os limites: política prescrita e não praticada, e escopo.
- **Revisão de texto** (skill `revisar-texto`) aplicada no mesmo dia; registro no `LEIA-ME.md` da versão.
- **REFERENCIAS.md da versão:** +5 entradas (Braggio e Silva 2023; Demogalski e Silva 2023, com título completo, p. 1-22 e DOI; Ferreira 2007; Lopes 2024; Silva e Jacomini 2018).

**Conferido nos PDFs em 28/10:**
- **Lopes (2024):** p. 5, 6, 8 e 15. A ideia da p. 6 é de Macedo e Silva (2022) e entra como *apud*.
- **Demogalski e Silva (2023):** p. 13, 15 e 20.
- **Musiau (2025):** p. 56, 62 e 126, pela numeração impressa.
- **Autoria invertida no nome de dois arquivos:** "Jacomini e Silva" é Silva; Jacomini. "Silva e Demogalski" é Demogalski; Silva.

**Pendências desta versão:**
- livro de Castel (trocar o *apud* pela citação direta e conferir a edição, 1998 ou 2005);
- Referencial Curricular do Ensino Médio de RO, para a educação financeira (E18);
- Gramsci no Cap. 2 (E5);
- ~~verificador ABNT e geração do `.docx`~~ ✔ feitos em 28/10. Instalado Python 3.12 portátil neste PC (`%LOCALAPPDATA%\Programs\Python312`, com python-docx e pywin32). O verificador saiu `OK` depois de dois ajustes: a obra resenhada na entrada de Ferreira ficou sem negrito, e o verificador passou a ignorar intervalos de anos no título, como o "(2002-2015)" de Silva e Jacomini. **`.docx` de conferência: `dissertacao_para_conferencia_2026-10-28.docx`**, gerado por `paginar_sumario.py` (73 títulos e legendas paginados).

**Pauta da reunião com o orientador** (`qualificacao/pauta-reuniao-orientador-pos-qualificacao.md` e `.docx`, data da reunião ainda a definir). Atualizada em 29/10 e 03/11/2026, e o `.md` e o `.docx` estão iguais.
- **Informe (seção 1):** entraram a mediação ideológica de 28/10 (6.3.2, 6.4.1, 6.4.2, leituras da banca e pendências) e o GitHub.
- **Seção 5, item 2:** passou a remeter à redação de 6.4.1 e pede que o orientador valide a leitura do Bolsa Família como "terreno ambíguo".
- **Seção 6:**
  - o produto técnico com o caminho `scripts/produto-tecnico/`;
  - a pergunta sobre publicar a regra e a base num repositório aberto;
  - o item 3, sobre dar ao orientador acesso de leitura ao GitHub.
- **O `.docx` estava atrasado em relação ao `.md`:** no produto técnico ainda trazia as três opções anteriores a 28/09 (nota técnica, painel, relatório por município). Foi alinhado ao `.md`, e a redação antiga continua recuperável pelo git. Os trechos foram inseridos com python-docx sobre o próprio `.docx`, sem regerar, para manter a formatação; a conferência visual no Word deu 5 páginas.
- **Correção de 03/11 (E18):** a seção 7 da pauta tratava a tese citada na arguição como "provavelmente uma dissertação da Unisinos" a confirmar. Ela já tinha sido identificada em 25/09: é Musiau (2025), tese de doutorado sobre a Escola do Novo Tempo em Rondônia, já citada em 6.3.2 e 6.4.2. A pauta, no `.md` e no `.docx`, passou a dizer isso; resta só confirmar com o examinador, que no áudio a descreveu como estudo de São Paulo. Na seção F do `apontamentos-banca.md`, a tese saiu da lista de "em aberto".

## Versão com as sugestões da banca — `dissertação_sugestao_banca/` (04/11/2026)

Versão separada para a reunião com o orientador, a pedido do autor, com título, problema, objetivos e hipótese reorientados e as demais sugestões da banca aplicáveis com as fontes disponíveis. **A raiz não mudou.** E1 a E4 continuam dependendo da decisão do orientador. Detalhes, itens não aplicados e pontos a discutir em `dissertação_sugestao_banca/LEIA-ME.md`. Word: `dissertacao_sugestao_banca_2026-11-04.docx` (117 p.); verificador ABNT `OK`.

**09/11/2026, na mesma versão (a raiz continua sem mudança):**
- **Cap. 7 redigido**: resposta ao problema (7.1), objetivo geral e os cinco específicos um a um (7.2), hipótese (7.3), limites e agenda (7.4) e produto técnico (7.5).
- **Quadro 3 (Lowi)** no fim de 6.3.2, com as duas políticas lado a lado; Lowi (1972, p. 299-300) e Souza (2006, p. 28) conferidos nos PDFs.
- **Suprimidos** a Tabela 3 (Porto Velho, cinco e dez maiores) e o Gráfico 4 (dez maiores) de 6.2.1, criticados na banca (B2, E23). Tabelas 4-12 → 3-11 e Gráficos 5-9 → 4-8.
- **Evidências empíricas de Musiau (2025)** em 6.4.2, com o Quadro 4 e as páginas conferidas (catorze entrevistas em três escolas; Cadernos do ICE). Em 6.5, o indício da bolsa de permanência (p. 71-73).
- Word: `dissertacao_sugestao_banca_2026-11-09.docx` (124 p.); verificador ABNT `OK`. Texto novo ainda sem validação do orientador; pontos de atenção no `LEIA-ME.md` da versão.
- Ferramenta: PyMuPDF, pypdf e cryptography instalados no Python portátil (o PDF de Musiau é cifrado).
- **Castel (tarde de 09/11):** conceitos fundamentados em 2.2 (propriedade social, sociedade salarial, filiação e desfiliação, supranumerários, bifurcação, sociedade salarial incompleta no Brasil), com Nardi (2003) e Ferreira (2007); aplicação ao Bolsa Família em 6.4.1. Nardi entrou nas referências (85). Word: `dissertacao_sugestao_banca_2026-11-09-castel.docx` (126 p.). Os dois PDFs "artigo_castel" em `literatura/indicacoes-banca/` são idênticos.
- **11/11/2026, E18 e E26:** Portaria SEDUC nº 3.037/2022 e Referencial Curricular do EM de RO (2021) em 6.4.2. Empreendedorismo como eixo, educação financeira no Pós-Médio e Avaliação Semanal (240 aulas) na matriz do tempo integral; nenhum dos documentos cita o ICE. **Fabrício Maciel (2014)** em 2.2 e 6.4.1. PDFs movidos para `artigos citados/` (caps. 2, 5 e 6), registrados em `organizacao-literatura.md`. Word `dissertacao_sugestao_banca_2026-11-11.docx` (130 p.); ABNT `OK`, 88 referências.

**18/11/2026, decisão do orientador sobre E1 a E4 (e C2, E16):** aprovou alterar o problema, os objetivos e a hipótese conforme a banca, **desde que a análise dos gastos seja mantida de alguma forma**. A reorientação da `dissertação_sugestao_banca/` passa a ser o caminho, com ajustes para deixar os gastos visíveis. Pendentes: decidir se a versão da banca vira a versão principal; escrever a 6.2.3 (confronto dos gastos). **Feito no mesmo dia:** problema (Caps. 1, 5 e 7) com a oração "que prioridades do Estado se expressam no gasto público destinado a cada uma"; título "uma análise comparativa da intervenção do Estado e do gasto público no Bolsa Família e na educação integral em Rondônia"; primeira frase dos resumos; parágrafo novo em 7.1. Word `dissertacao_sugestao_banca_2026-11-18.docx`; ABNT `OK`, 88 referências. O verificador lê a raiz por caminho fixo: para a versão da banca, rodar uma cópia com `PROJ` apontando para a pasta. **6.2.3 redigida (18/11):** Tabela 8 e Gráfico 8 novos (script `confronto_bf_pei_cap6.py`, saída `Dados pesquisa/confronto_bf_pei.csv`); renumeração das Tabelas 8 a 11 para 9 a 12 e do Gráfico 8 para 9; detalhes e pontos a validar no LEIA-ME da versão. Word 2026-11-18 com 133 páginas. **Gasto por estudante (E24, 18/11):** Tabela 9 nova na 6.2.3 (Censo Escolar 2019 a 2025, 20 escolas da rede): de cerca de R$ 2 mil (2019 a 2023) para R$ 1.139 em 2025, com matrículas quase estáveis. Tabelas seguintes renumeradas até a 13; Word com 134 páginas. **Castel pelos artigos (E15, 18/11):** Brandão (2002), Diógenes (2012) e F. Maciel (2019) em 2.2 e 6.4.1; 91 referências; PDFs em `literatura/artigos citados/` (ver `organizacao-literatura.md`). **Bloco 2 (18/11):** resumos finais; tempo verbal; Lasswell no original (Caps. 1 e 5); Cap. 3 conferido (`conferencia-paginas-cap3.md`); `qualificacao/quadro-respostas-banca.md`/.docx; produto técnico com gasto por estudante (só o .md; pandoc ausente). Na raiz, o `dissertacao_para_conferencia_2026-10-28.docx` modificado só tem uma quebra de parágrafo acidental (04/11) em 6.2.1.

**24/11/2026, E23 (tabela municipal):** na versão da banca, nova **Tabela 3** em 6.2.1, com os 52 municípios em quartis de pobreza registrada no CadÚnico (dez/2025) por mil habitantes, e novo **Apêndice B** (Tabela 15) município a município. Achados: o quartil mais pobre tem 57,6% de extrema pobreza entre os pobres (32,4% no menos pobre), recebe 54,2% do valor transferido e tem a menor razão atendidas/em pobreza (104,0% contra 137,7%); no ensino médio, só 4,5% das matrículas em tempo integral, contra 12,0% a 13,4% nos demais (5,0% sem Porto Velho). Script `tabela_municipal_bf_pobreza.py` (raiz), saídas `Dados pesquisa/bf_pobreza_municipios_2025.csv` e `bf_pobreza_quartis_2025.csv`. Tabelas 3 a 13 renumeradas para 4 a 14. O `md2docx.py` da versão passou a dar largura proporcional ao texto também às Tabelas (antes só aos Quadros). Word `dissertacao_sugestao_banca_2026-11-24.docx` (148 p.); ABNT `OK`, 98 referências. **Cap. 3 (E10, E11, E12, E29):** a 3.5 da versão da banca já tem primeira redação; proposta de aprofundamento com Maciel, Jacomeli e Brasileiro (2017, *Educação & Sociedade*), indicação da banca em `literatura/banca-qualificacao/`. **Escrita em 24/11 após validação da estrutura:** cinco parágrafos novos na 3.5 (primeira formulação da categoria e seu deslocamento; as duas dimensões do Burareiro e a hipótese; politecnia × omnilateralidade; critério para 6.4.2), nove citações diretas conferidas no PDF. Referências: 99. Word `dissertacao_sugestao_banca_2026-11-24-v2.docx` (149 p.). E10, E11, E12 e E29 passam a ✅.

**24/11/2026, conciliação do `apontamentos-banca.md` com a versão da banca:** E6, E8, E13 e E19 passaram a ✅ (o texto já os tratava); E5, E17 e E21 seguem 🔄 com o que falta anotado. **E27, escrito em 24/11 após validação (Tabela 14 em 6.4.2, frase em 7.3; INEP 2026a = microdados, 2026b = taxas de rendimento; 100 referências; Word `dissertacao_sugestao_banca_2026-11-24-v3.docx`, 151 p.; E27 e E28 passam a ✅):** taxas de rendimento por escola do INEP, 2019 a 2025 (`~/Downloads/inep_taxas_rendimento/`), ponderadas pela matrícula do Censo; script `rendimento_escolas_programa.py`, saídas `Dados pesquisa/rendimento_escolas_estaduais_ro_2019_2025.csv` e `rendimento_programa_x_rede_2019_2025.csv`. No Ensino Médio, as 20 escolas da rede têm abandono de 0,1% a 2,6% contra 2,8% a 8,2% nas demais estaduais, e aprovação de 93,0% a 97,5% contra 84,5% a 91,0%; a matrícula do EM nelas cai de 5.198 para 3.548 (2019 a 2025), enquanto nas demais sobe de 47.994 para 59.219. **Armadilha:** nas planilhas de 2019 e 2020 os códigos de coluna do INEP não correspondem aos rótulos; os Anos Finais estão em `tap/tre/tab_F04`, não em `F58` (que é o 1º ano).

**24/11/2026, E25 (relações de força), escrito após validação:** cinco parágrafos em 6.3.2, antes do Quadro 3. O PEI funcionou em 2023 antes da LC 1.214; o PLC 44/2023 chegou à Assembleia e foi aprovado no mesmo dia (13/12/2023), em sessão extraordinária remota, sem debate, 20 a 0; o conflito registrado (SINTERO e MPRO, jan./2024; Indicação 1.600/2023) é sobre condições de trabalho e gratificação, não sobre o modelo. Quadro 3 (linha da arena), Quadro 2 e Cap. 7 (7.2) atualizados. Referências: 106 (LC 1.214 passou a Rondônia, 2023a; Mensagem 235 = 2023b; ata = 2023c; notas taquigráficas = 2023d; notícia da SEDUC = 2023e; Crispin, 2023; SINTERO, 2024). Fontes em `literatura/relacoes-de-forca-pei/`. Word `dissertacao_sugestao_banca_2026-11-24-v4.docx` (155 p.). E25 e E21 passam a ✅. **Verificador ABNT ajustado:** quando a entrada cita outro ano no título ("revoga a Lei nº 4.202, de 2017"), o ano com letra passa a prevalecer; a raiz continua `OK` com 84 referências. **Descartado:** a "Resolução SEDUC nº 163/2025" que a busca trouxe é de São Paulo, não de Rondônia. O site do SINTERO estava fora do ar; a matéria foi lida na reprodução do Tudo Rondônia.

## Referências — skill `referencias-abnt` (15/09/2026)

Skill nova em `.claude/skills/referencias-abnt/` (SKILL.md + `references/modelos-nbr6023.md` com os modelos por tipo e o resumo da **Emenda 1:2025** lida do PDF do orientador + `scripts/conferir_referencias.py`). **Rodar o verificador antes de todo `.docx` de entrega**: `python .claude/skills/referencias-abnt/scripts/conferir_referencias.py` (ordem, homônimos, forma, cruzamento citação ↔ referência nos dois sentidos; sai `OK` hoje).

**Aplicado em 15/09/2026:**
- Mecânico: 5 erros de ordem corrigidos (CAVALIERE 2007<2010, MACIEL et al.<MANACORDA, MOURA<MUSIAU, NETTO<NOSELLA, RONDÔNIA em ordem cronológica); `IBGE — INSTITUTO…` → `IBGE.`
- Cruzamento A — normas citadas só pelo número ganharam citação autor-data na primeira menção substantiva de cada capítulo: `(Brasil, 2004/2021/2023/2024)`, `(Rondônia, 2017/2023/2024)` nos Caps. 1, 4, 5 e 6.
- Cruzamento B — fontes de dados citadas: VIS Data `(Brasil, 2026)` e IPCA `(IBGE, 2026)` em 5.3.1 e 6.2.1/6.2.2; **entrada nova do Portal da Transparência** (CGE-RO, acesso 10 ago. 2026) citada como `(Rondônia, 2026a)` em 5.3.1 e 6.2.2. A resposta da GEI passou a `(Rondônia, 2026b)` (3 citações).
- Cruzamento C — retiradas da lista por não terem PDF no acervo nem citação: Ribeiro (1986), Teixeira (1994) e Portaria 2.038/2024 (a Portaria 1.861 voltou a ser só `2024`). Lista: 69 entradas.
- **Negrito no título (15/09/2026):** adotado o destaque da NBR 6023 (8.2), no padrão que o orientador usa em Maciel et al. (2024): título do livro/tese/documento, **periódico** no artigo, livro no capítulo, `Anais [...]` no evento, diário na lei, designação do ato na portaria avulsa; subtítulo sem destaque; obra sem autor sem destaque. Marcado com `**…**` no `.md` (o `md2docx.py` converte); o verificador aponta entrada sem negrito, com dois negritos ou com subtítulo dentro do negrito.
- **Pendência:** `OCCHI, Bruno et al.` é a única entrada abreviada; a convenção é listar todos os autores. Falta o PDF em `literatura/` para completar. **26/11/2026:** PDF baixado em `literatura/banca-pendentes-2026-11/`; os autores são Bruno Occhi, Ivana Carneiro Almeida, Jorge Fulgêncio Silva Chaves e Ciro Meneses Santos **Entrada completada nas duas `REFERENCIAS.md` em 26/11/2026** (quatro autores, p. 1-15 conferidas nos fólios impressos, link e data de acesso); verificador `OK` (raiz 84, versão da banca 106). A citação de 2.2 passou de "p. 11" para "(Occhi et al., 2022, p. 10-11)" nas duas versões, a pedido (Word da versão da banca regerado: `dissertacao_sugestao_banca_2026-11-26.docx`, 155 p.): na p. 11, a NGP aparece como "recomendações neoliberais" em choque com o Estado de bem-estar da CF/1988; a ideia de o público adotar a lógica do privado está na p. 10 (via Brettas).

## Capítulos

| Cap. | Arquivo | Autoria | Situação |
|------|---------|---------|----------|
| — | `capitulos/00-pre-textuais.md` | João Pablo | 🟩 Resumo, **resumen** (espanhol) e abstract, mais lista de siglas; seções vazias de dedicatória, agradecimentos e epígrafe (opcionais, 14/09/2026). Capa, folha de rosto, folha de aprovação, listas e sumário são gerados pelo `md2docx.py`. **Resumo, resumen e abstract reescritos em 14/09/2026** (472/500/462 palavras, dentro dos 150–500 da NBR 6028): problema → método → fontes (agora com os indicadores via LAI) → BF (R$ 218→733; concentração 32,8%→38,0%) → educação integral como **política de dois programas** que o orçamento não separa (Novo Tempo >80% do gasto específico em 6 dos 7 exercícios) → retração de 47,1%, 0,50%→0,21%, federal 97,8%→31,7%, rede de 20 escolas em 13 municípios → IDEB 4,56→4,88 sem elevação sustentada → conclusão em grau hedged ("os resultados permitem interpretar"). Mantidos "custos" (como no título) e "eficácia" (como no objetivo geral do Cap. 1); a troca por "recursos mobilizados" (item 2 do plano operacional) mexe no título e fica para decisão com o orientador. **Completo em 08/09/2026:** área (Ciência Política), linha (Políticas públicas, indicadores e desigualdades sociais), banca com titulares e suplentes, logos UNIR e PPGPP na capa, e o texto passou a ir à banca como **qualificação** (não como defesa) |
| 1 — Introdução | `capitulos/01-introducao.md` | João Pablo | 🟩 Escrito + revisado (20/07/2026); citações conferidas (`conferencia-paginas-cap1.md`) |
| 2 — Políticas Públicas e a Natureza do Estado | `capitulos/02-politicas-publicas-natureza-do-estado.md` | João Pablo | 🟨 Rascunho importado |
| 3 — Sustentabilidade Social: concepções em disputa | `capitulos/03-sustentabilidade-social.md` | João Pablo | 🟨 Rascunho importado |
| 4 — Bolsa Família e Educação Integral | `capitulos/04-bolsa-familia-educacao-integral.md` | João Pablo | 🟩 **Reescrito em 08-09/09/2026** para atender aos quatro pedidos da revisão de 01/09. Estrutura de 4.2: 4.2.1 três experiências (Cavaliere 2010, Chagas 2023, Pacheco 2011, Guimarães e Souza 2018); 4.2.2 disputa conceitual, com a tipologia de quatro concepções de Cavaliere (2007) e Barcelos e Moll (2023); 4.2.3 politecnia (Saviani 2007, Nosella 2007, Moura, Lima Filho e Silva 2015); 4.2.4 do Projeto Burareiro ao PEI (Maciel et al. 2024); 4.2.5 e 4.3 reescritos para recolher o percurso. **Achado:** o conceito de sustentabilidade social, que organiza a dissertação, tem origem empírica no balanço do Burareiro (Maciel et al., 2024, p. 17). Título de 4.3 mudou para "duas políticas", evitando o termo "desenho" sem antecipar o critério dele |
| 5 — Percurso Metodológico | `capitulos/05-percurso-metodologico.md` | João Pablo | 🟩 Rascunho + revisado (15/07/2026). **Reorganizado em 08/09/2026** pelos áudios: ficou com quatro seções (5.1 Pressupostos; 5.2 A abordagem histórico-crítica; 5.3 Procedimentos técnicos de investigação; 5.4 Limites do estudo e questões éticas). O antigo 5.4 (mediações) foi para 6.1 |
| 6 — Resultados (mediações econômica/política/ideológica) | `capitulos/06-resultados.md` | João Pablo | 🟨 Em redação (23/07/2026): 6.1.1 (custo da transferência de renda, série consolidada BF+Auxílio Brasil, Gráfico 1), 6.2.1 (BF), 6.2.2 (PEI: PPP/ICE) e 6.3 (ideológica: BF=sobrevivência neoliberal/redistributivo; PEI=ideia contra-hegemônica capturada por desenho neoliberal) escritos. Citações diretas de Lowi (1972) e Lasswell (1984), sem apud. 6.2.2 e 6.3.2 corrigidos (23/07/2026) com as leis reais (LC 940/17, LC 1.214/23, Portaria 1.861/24): genealogia, PPP via art. 28, GIEI e jornada — [VERIFICAR NA LEI] resolvidos. **6.1.2 escrito em 10/08/2026** (investimento no PEI: fonte e validação do dado, Tabela 1, Gráfico 3, retração real de 71,7% desde 2021, retirada do custeio federal, desaparecimento da rubrica própria). **Renumerado em 08/09/2026** (áudios do orientador): o antigo 5.4 entrou como **6.1 Conceitos analíticos: as mediações** e tudo desceu um nível — a mediação econômica é 6.2, a política 6.3, a ideológica 6.4. Falta: **6.2.3** (confronto entre as duas políticas — desbloqueado, as duas séries estão em R$ dez/2025) e **6.5** (síntese). **Para a qualificação ele dispensou o Cap. 6 pronto:** basta indicar o que entra em cada item, mas 6.2.1 e 6.2.2 devem ter "bastante gráficos e tabelas". **6.2.1 ampliado em 08/09/2026:** Tabela 1 (síntese anual), Tabela 2 (concentração territorial), Gráfico 2 (decomposição indexada do crescimento) e Gráfico 3 (dez maiores municípios). O capítulo passou de 1 tabela e 3 gráficos para 3 tabelas e 5 gráficos, mais a Tabela 4 no Apêndice A com os 52 municípios. **28/10/2026:** 6.3.2, 6.4.1 e 6.4.2 ampliados e revisados, e levados à raiz no mesmo dia (ver a seção "Pós-qualificação") |
| 7 — Considerações Finais | `capitulos/07-consideracoes-finais.md` | João Pablo | 🟨 Só a indicação de conteúdo para a qualificação (11/09/2026); redação após a banca |
| — | `REFERENCIAS.md` | — | 🟩 69 entradas, NBR 6023:2018 + Emenda 1:2025, verificador `OK` em 15/09/2026 (skill `referencias-abnt`) |
| — | `APENDICES.md` | João Pablo | 🟩 Apêndice A criado em 08/09/2026: Tabela 4 com os 52 municípios (famílias/mês e valor real em 2019 e 2025, variação e participação). Gerado a partir de `bf_tabela_municipios.csv` |

## Pendências conhecidas (ver também `CLAUDE.md`)

- **Dados reais dos 52 municípios de RO** — ✔ lado **Bolsa Família** coletado e processado (VIS Data 3, em `dados pesquisa/`); falta o lado **Educação Integral/PEI** (investimento via SEDUC/Transparência-RO). Nunca usar dado simulado como real no Cap. 6.
- **Folha das gratificações docentes (SEGEP) — solicitada em 18/11/2026** por e-mail a cgrh@segep.ro.gov.br: rubricas da gratificação da Escola do Novo Tempo (LC 940/2017), da GIEI (LC 1.214/2023) e do Projeto Guaporé (Lei 4.202/2017), de jan/2019 a dez/2025, com valor e número de servidores por mês e, se houver, por função, escola ou município e fonte de recurso; dados agregados, sem identificar servidores (LGPD, LAI). Serve a E24 (gasto com profissionais e por aluno) e à separação GIEI × Novo Tempo em 6.2.2. Os Caps. 5 e 7 da versão da banca já dizem "solicitada à SEGEP". Aguardando resposta.
- **Literatura da banca, busca de 26/11/2026:** ver `literatura/banca-pendentes-2026-11/LEIA-ME.md` (Netto 2001, Bianchi 2006, Occhi et al. 2022, teses sobre o PBF, resenhas; livros sem acesso aberto listados). Harvey (E15) já estava em `literatura/artigos não citados/`. **Incorporado em 26/11/2026** na versão da banca (2.2, 2.3, 3.2, 6.4.1); E15 passa a ✅; Word `dissertacao_sugestao_banca_2026-11-26-v2.docx` (156 p.), ABNT `OK` com 107 referências.
- **Triangulação IPS × ISS** ainda não confirmada com o orientador.
- ~~**"Quadro Cintia"** (tabela comparativa de concepções de Estado) ainda não incorporado.~~ ✔ Incorporado em 15/07/2026 como **Quadro 1** no Cap. 2 (seção 2.1), adaptado aos três polos a partir de Silva (2023, p. 193, = Cintia Adélia da Silva) e Maciel (2022).
- Toda citação de página precisa ser conferida no PDF de `literatura/` (skill `citar-com-pagina`) — os rascunhos importados trazem páginas que valem reconferir.
- **Transformismo — fontes baixadas em 18/09/2026** em `literatura/transformismo-gramsci/` (ver `LEIA-ME.md` lá): Barbosa e Silva (2024, *Educação em Revista*; definição na p. 5 e aplicação à educação integral de Pernambuco, matriz ICE), Fresu (2018, *Novos Rumos*), Silva (2010, *Verinotio*, remete a Gramsci, 2002, p. 248 = vol. 5, Caderno 19, § 24). Fonte primária (Cadernos, v. 5 e v. 3) e Coutinho (1999) sem PDF aberto: buscar na biblioteca. Falta só conferir o fólio pela skill `citar-com-pagina` e inserir a citação em 6.4.2.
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
- ✅ **GitHub (29/10/2026):** remoto `origin` = https://github.com/pabloeppgg-maker/dissertacao (privado), com `main` rastreando `origin/main`. Para subir alterações, basta `git push`. Neste PC o git é o PortableGit 2.56 (`%LOCALAPPDATA%\Programs\PortableGit`), e o login no GitHub fica guardado pelo Git Credential Manager.
  - **Histórico reescrito antes do primeiro push:** os 7 CSVs de `Dados pesquisa/dados_empenho_seduc/` (2019 a 2025, até 110 MB) passavam do limite de 100 MB do GitHub. Saíram de todos os commits e entraram no `.gitignore`. Continuam no disco, e só o `nome_dos_campos.txt` segue versionado. Por isso os hashes de commit anteriores a 29/10 mudaram; a pauta pós-qualificação, por exemplo, passou de `2dd5fdf` para `25e02d3`.
  - **Fora do git:** os dados de remuneração (`Dados pesquisa/remuneracao_seduc/`, que têm nomes e salários de servidores), o PDF do Regimento, o `.mp3` da qualificação, e a cópia "(1)" da apresentação. O produto técnico (`scripts/produto-tecnico/`: relatório em `.md`, `.docx` e prévia em PDF, figuras, `md2docx_produto.py` e a revisão de 28/09) entrou no git em 29/10. A base `empenhos_educacao_integral.xlsx` e o `regra_pei.py` já estavam versionados.
- ✅ **Acervo migrado do Zotero** — 118 PDFs importados para `literatura/` (total: 132 PDFs), nomeados no padrão `Autor - Ano - Título.pdf` a partir do banco `zotero.sqlite`. Zotero permanece intacto.
  - 8 arquivos ficaram como `[sem-metadados] <chave>.pdf` (anexos soltos no Zotero, sem item-pai) — renomear depois.
  - 11 itens do Zotero têm o PDF ausente no disco (não baixados/linked) — reimportar do Zotero se forem necessários.

## Fluxo (do CLAUDE.md)

Por trecho novo: (1) proponho estrutura → (2) você valida → (3) escrevo com citações já conferidas → (4) reviso (`revisar-texto`) antes de fechar. Não escrevo capítulo inteiro de uma vez.
