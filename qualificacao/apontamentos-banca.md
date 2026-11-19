# Apontamentos da banca de qualificação (23/09/2026)

Controle das respostas aos comentários da banca. Fonte: `COMENTÁRIOS sobre dissertação do Pablo.docx` (páginas referentes à versão de 18/09/2026) e gravação `2026_09_23_14_qualify_Pablo.mp3` (transcrição em `transcricao-qualificacao-2026-09-23-large-v3.md`).

Este arquivo serve de base para a carta-resposta à banca. Cada item registra o apontamento, a resposta e onde ela foi aplicada.

**Versionamento:** desde 29/10/2026 o projeto tem cópia no GitHub, em repositório privado: https://github.com/pabloeppgg-maker/dissertacao. O histórico de commits mostra o que mudou no texto em resposta a cada apontamento. A versão de 28/10 (E5, E15, E18, E25, E26 e as leituras da seção F) está em `bddbc70`, e o `.docx` de conferência dela em `23294b5`. A gravação `.mp3` da qualificação não vai para o GitHub e fica só no disco; a transcrição e este arquivo estão versionados.

**Pauta da reunião com o orientador:** `pauta-reuniao-orientador-pos-qualificacao.md` e `.docx`, iguais desde 03/11/2026, com data ainda a definir. Os itens que dependem de decisão do orientador entram nela assim:

| Seção da pauta | Itens |
|---|---|
| 1. Informe | A, B e C1, C3 e C4 (feitos). Também o andamento de E5, E15, E18, E25 e E26 (versão de 28/10, ainda não vista pelo orientador) e o GitHub |
| 2. Reorientar o problema | E1, E2, E3 e E12 |
| 3. Objetivos específicos | E4 |
| 4. Hipótese | C2 e E16 |
| 5. Questões conceituais | E10 e E11, E15 e E25 (validar o "terreno ambíguo" de 6.4.1), E29 e E14 |
| 6. Forma e produto | A2, D1 (com a pergunta sobre publicar a regra e a base em repositório aberto) e o acesso do orientador ao GitHub |
| 7. Encaminhamentos | comentários escritos do examinador, livros sem acesso aberto (seção F), tese citada (E18, já identificada: Musiau, 2025) e cronograma (E20, E25, E26) |

Depois da reunião, registrar aqui as decisões, item por item.

**Status:** ✅ feito · 🔄 em andamento · ⏳ aguardando decisão · ⬜ a fazer

---

## A. Ajustes de forma

| # | Pág. | Apontamento | Resposta | Onde | Status |
|---|---|---|---|---|---|
| A1 | 3 | Resumo sem referências e com até 500 palavras (NBR 6028) | O resumo tem 388 palavras, portanto dentro do limite. Retirada a indicação de ano "(2023)" junto a Maciel no resumo, no *resumen* e no *abstract*; o autor segue nomeado sem remissão bibliográfica. | `capitulos/00-pre-textuais.md` l. 22, 28, 34 | ✅ |
| A2 | 50 | Capítulo não precisa começar em nova página | Pendente de confirmação com o orientador, pois a NBR 14724 e o modelo do PPGPP costumam pedir seção primária em página própria. Se aprovado, basta tirar o `doc.add_page_break()` entre capítulos em `scripts/md2docx.py`. | `scripts/md2docx.py` (laço principal) | ⏳ |
| A3 | 50 | "apresentadas na seção 6.1": é mesmo 6.1? | A seção está correta (as mediações são detalhadas em 6.1), mas a redação dava a entender que elas já haviam sido apresentadas. Reescrito como remissão adiante: "detalhadas na seção 6.1" e "que a seção 6.1 detalha". | `capitulos/05-percurso-metodologico.md` l. 10 e 39 | ✅ |
| A4 | todas | "Não é Tabela, é Quadro" | Pela Norma de Apresentação Tabular do IBGE, os elementos com dados numéricos são **tabelas**, e o nome foi mantido. O que os fazia parecer quadros era a grade fechada. O gerador agora forma as tabelas abertas (traço acima, sob o cabeçalho e abaixo, sem traços verticais) e mantém a grade só nos quadros textuais (Quadro 1). | `scripts/md2docx.py` (`tabela_aberta`) | ✅ |
| A5 | 73 | De onde vem o aumento de R$ 1,70 mi para R$ 10,69 mi? | Incluída a remissão à Tabela 4, que traz a série do repasse ordinário: "que a Tabela 5 registra e o Gráfico 6 evidencia" (Tabela 4 e Gráfico 7 antes das renumerações dos itens B2 e C1). | `capitulos/06-resultados.md` l. 220 | ✅ |
| A6 | (não apontado) | Remissão errada na seção 6.2.3 | "Tabelas 1 e 3" corrigido para "Tabelas 1 e 4", hoje "Tabelas 1 e 5" após a renumeração do item C1 (a série de gasto da educação integral). | `capitulos/06-resultados.md` l. 311 | ✅ |

## B. Gráficos

| # | Pág. | Apontamento | Proposta | Status |
|---|---|---|---|---|
| B1 | 63 | Gráfico 3: escala confusa (valores entre parênteses); o gráfico é necessário? | Mantido, porque sustenta o argumento de que o crescimento foi de intensidade e não de abrangência. Os rótulos agora trazem a leitura pronta ("5,3 vezes o de 2019"), o eixo diz "Índice (2019 = 100)", a linha de 100 é identificada como nível de 2019 e uma Nota sob a fonte explica como ler o índice e por que as séries de valor ficam abaixo de 100 em 2020-2021. | ✅ |
| B2 | 64 | Tabela 2 e Gráfico 4 redundantes; comentar que Porto Velho tem mais da metade do que vai aos dez maiores; mostrar todos os municípios? | Gráfico 4 retirado (repetia a Tabela 2; também citado como incompreensível na arguição, E23). Novo parágrafo: Porto Velho recebe 52% do que vai aos dez maiores em 2019 e 54% em 2025. A Nota da Tabela 2 remete à série dos 52 municípios (Apêndice A, Tabela 11). Os Gráficos 5 a 10 passaram a 4 a 9. Corrigida também a afirmação de que a alta era contínua em todos os cortes: em Porto Velho há recuo em 2024. | ✅ |
| B3 | 67 | Gráfico 6 (agora 5): R² baixo, alta dispersão, não confiável como regressão | Retirados a reta ajustada, a equação e o título embutido; mantidos n, Pearson, Spearman e R² = 0,11, com vírgula decimal. Depois, no item C1, esse gráfico foi substituído pelo de dois painéis contra a pobreza registrada. O texto passa a dizer que a dispersão é alta e que o dado indica uma tendência, não um modelo. A equação continua registrada em `resultado_correlacao.txt`. | ✅ |

## C. Acréscimos de análise

| # | Pág. | Apontamento | Proposta | Status |
|---|---|---|---|---|
| C1 | 65, 78 | Incluir uma variável de pobreza por município (extrema pobreza, baixa renda, desemprego) como base de comparação entre as duas políticas | Dados coletados: famílias em pobreza e extrema pobreza no CadÚnico, 52 municípios, dez/2019 a dez/2025 (API MI Social/SAGI-MDS, `cadunico_pobreza_ro.py`). Inserido no Cap. 6 (25/09): nova **Tabela 2** (cobertura da pobreza registrada: 73,9% em 2019 → 108,5% em 2025, acima de 100% pela regra de proteção do art. 6º da Lei 14.601); Porto Velho tem 41,9% da pobreza registrada e 38,0% do valor (2025); novo Gráfico 5 de dois painéis (transferência × pobreza r = 0,97; tempo integral × pobreza r = −0,29, Spearman n.s.). Desemprego municipal: não há série anual; declarar o limite. Textos legais baixados para `literatura/normas-bolsa-familia/` (Decretos 9.396/2018, 10.852/2021, 11.013/2022 e Lei 14.601/2023) e decretos incluídos nas referências; as letras de 2021 passaram a 2021a (Decreto 10.852), 2021b (Lei 14.284) e 2021c (Portaria STN 710), também no texto. As Tabelas 2 a 11 passaram a 3 a 12 (a de concentração é agora a Tabela 3). Verificador ABNT: OK | ✅ |
| C2 | 14, 47 | Hipótese de inter-relação dialética: o BF ajuda a manter o aluno no integral, e o integral ajuda a sair da pobreza e do BF | Incorporar à introdução (hipótese) e à seção 6.5 (articulação das mediações), tratando as duas políticas como momentos de uma mesma totalidade **18/11/2026, decisão do orientador:** aprovou alterar problema, objetivos e hipótese conforme a banca, desde que a análise dos gastos seja mantida de alguma forma. A versão `dissertação_sugestao_banca/` já aplica a mudança; falta conferir se os gastos ficaram visíveis o bastante (problema, título, objetivo (b), 6.2.3). | 🔄 |
| C3 | 14, 47 | Há evidências em RO sobre a efetividade da educação integral contra a pobreza? Em que proporção o integral gera empregos e sustentabilidade social? | Busca feita (25/09): **não há estudo de efeito sobre renda, emprego ou pobreza para Rondônia**; há duas dissertações de caráter curricular/político (Carvalho, UNIR, 2018; dissertação da Unisinos sobre a parceria SEDUC-RO/ICE, 2017–2022). Fora de RO: efeitos sobre proficiência em PE (Rosa et al., 2022) e SP (Martuscelli Júnior, 2024, USP); a estimativa de +18% de renda de egressos vem do próprio Instituto Sonho Grande, financiador do modelo. Críticas: Freitas (2016) sobre a Portaria 1.145; estudos sobre ICE na Paraíba e no Acre. Proposta: declarar a lacuna e ler as avaliações de impacto criticamente | 🔄 |
| C4 | 89 | Variação do SAERO (LP +10 e −8): dá para concluir algo? Há explicação oficial? | Inserido no Cap. 6, seção 6.4.2 (25/09), em três parágrafos após o comentário do Gráfico 9. Sem explicação oficial nas divulgações consultadas. A série avaliada foi a 2ª do EM em 2023 e 2024 (Pontes, 2023; Santos, 2025; notícias oficiais salvas em `literatura/saero/`), o que afasta troca de série como causa da alta de 2024; para 2025 a planilha da SEDUC não identifica a série. A participação (86%, 95%, 89%) não explica o pico. Limite de desenho: cada edição afere uma turma diferente, e três pontos não autorizam conclusão sobre efeito. Referências incluídas; verificador ABNT: OK | ✅ |

## D. Produto técnico

| # | Pág. | Apontamento | Proposta | Status |
|---|---|---|---|---|
| D1 | 92 | Qual é a ideia do produto que sairá da dissertação? | Acertado com o orientador: relatório técnico à SEDUC/GEI com metodologia de identificação e monitoramento do gasto com a educação em tempo integral + base de dados dos empenhos (Res. CONSEA 732/2024, art. 42, § 1º, II, X e XIII). Versão preliminar em `scripts/produto-tecnico/` (28/09), a discutir na reunião pós-qualificação. Versionada no GitHub desde 29/10, com a base e o `regra_pei.py` | 🔄 |

## Comentários de apreço (sem ação)

- p. 23: epígrafe considerada "muito importante".
- p. 34: "Boa conclusão."
- p. 65: Gráfico 5 elogiado.

## E. Apontamentos orais (gravação)

Reconstruídos da transcrição `transcricao-qualificacao-2026-09-23-large-v3.md`; a do modelo `small` fica só como registro. A gravação cobre os cerca de 44 min finais da fala da banca. Nomes próprios e termos técnicos saíram deformados no áudio, e os marcados com (?) precisam de confirmação.

**Documentos que ainda vão chegar:** o examinador disse que preparou **cerca de 16 páginas de comentários** (0:00:56) e que vai **mandar as sugestões e "perguntinhas"** por escrito (0:07:15; 0:40:20). Quando chegarem, cruzar com esta seção.

### E.1 Problema, hipótese e objetivos

| # | Tempo | Apontamento | Proposta | Status |
|---|---|---|---|---|
| E1 | 0:00:00–0:00:42; 0:39–0:41 | **Reorientar a comparação.** Deixar de identificar qual política dá "maior retorno social" e investigar como cada uma intervém em dimensões distintas da reprodução social e do enfrentamento das desigualdades. "Menos comparação custo e retorno" entre duas políticas não equivalentes, "e mais análise comparativa das formas de intervenção do Estado" sobre a reprodução social. Não é abandonar a proposta, é reorientar. | Afeta problema, hipótese, objetivo geral, Cap. 5 (l. 10), considerações finais e talvez o título. **Decidir com o orientador antes de reescrever.** **18/11/2026, decisão do orientador:** aprovou alterar problema, objetivos e hipótese conforme a banca, desde que a análise dos gastos seja mantida de alguma forma. A versão `dissertação_sugestao_banca/` já aplica a mudança; falta conferir se os gastos ficaram visíveis o bastante (problema, título, objetivo (b), 6.2.3). | 🔄 |
| E2 | 0:01:22–0:02:42 | A introdução é adequada ao objeto, mas o problema cai no **custo-benefício**, que o próprio texto quer superar. Pensar em reformular o problema. | Depende do E1 **18/11/2026, decisão do orientador:** aprovou alterar problema, objetivos e hipótese conforme a banca, desde que a análise dos gastos seja mantida de alguma forma. A versão `dissertação_sugestao_banca/` já aplica a mudança; falta conferir se os gastos ficaram visíveis o bastante (problema, título, objetivo (b), 6.2.3). | 🔄 |
| E3 | 0:03:35–0:04:06 | "**Eficácia da sustentabilidade social**" (objetivo geral) é expressão imprecisa. | Reformular o objetivo geral **18/11/2026, decisão do orientador:** aprovou alterar problema, objetivos e hipótese conforme a banca, desde que a análise dos gastos seja mantida de alguma forma. A versão `dissertação_sugestao_banca/` já aplica a mudança; falta conferir se os gastos ficaram visíveis o bastante (problema, título, objetivo (b), 6.2.3). | 🔄 |
| E4 | 0:04:06–0:07:15 | **Objetivos específicos** têm de dialogar com a estrutura do texto e com as três mediações. Sugestão lida pelo examinador (reconstituída): (1) analisar a trajetória histórica e institucional do Bolsa Família e da educação integral em RO (2019–2025); (2) examinar a evolução e a composição dos recursos públicos das duas políticas, identificando prioridades, tendências e distâncias; (3) analisar os arranjos políticos e institucionais e os sujeitos envolvidos; (4) identificar as concepções de Estado e de sustentabilidade social presentes nas duas políticas, considerando as perspectivas neoliberal, de bem-estar social e contra-hegemônica; (5) analisar, pela articulação das mediações econômica, política e ideológica, as contradições, os limites e as possibilidades das duas políticas no enfrentamento das desigualdades sociais e educacionais. | Adotar como base, conferindo com o texto escrito que ele enviar **18/11/2026, decisão do orientador:** aprovou alterar problema, objetivos e hipótese conforme a banca, desde que a análise dos gastos seja mantida de alguma forma. A versão `dissertação_sugestao_banca/` já aplica a mudança; falta conferir se os gastos ficaram visíveis o bastante (problema, título, objetivo (b), 6.2.3). | 🔄 |

### E.2 Capítulo 2 (Estado e políticas públicas)

| # | Tempo | Apontamento | Proposta | Status |
|---|---|---|---|---|
| E5 | 0:08:14–0:09:05 | **Apropriar-se mais de Gramsci:** aparelhos privados de hegemonia, como o Estado capitalista se estrutura, consenso na construção da política. | Reforçar o capítulo. **28/10, versão nova:** 6.4.2 ancorada no Estado ampliado da seção 2.3 (Borja, 2023, p. 91) e em Silva e Jacomini (2018, p. 931) ("consenso passivo"); argumento do consenso codificado em portaria. Falta reforçar Gramsci no Cap. 2 | 🔄 |
| E6 | 0:09:54–0:10:01; 0:12:29 | Fazer o debate das **mediações entre Estado, classes sociais e relações de produção** em teoria marxista; incorporar mais claramente as **relações de classe**. | Reforçar o capítulo | ⬜ |
| E7 | 0:10:28–0:11:18 | Indicação de leitura: **Janete M. Lins de Azevedo, *A educação como política pública*** (no áudio, "Maria Janete ... Azevedo, Educação como Política"; nome a confirmar). Trabalha os tipos de Estado (liberal, bem-estar, neoliberal) e a política educacional como expressão histórica de relações sociais, e não como produto técnico-administrativo. | Obter o PDF para `/literatura/` e incorporar | ⬜ |
| E8 | 0:13:14–0:14:22 | **Mascaro** (p. 22) é ótimo, mas logo depois o texto dá um salto e passa ao assunto seguinte sem fazer a mediação. Isso acontece também em outros pontos. Manter Mascaro presente no Cap. 2. | Costurar a passagem da p. 22; procurar outros saltos | ⬜ |
| E9 | 0:14:30–0:15:04 | **Serviço Social marxista do Rio de Janeiro**: boa escola, "fundada pelo José Paulo Netto" (no áudio, "José Paulo Terra"), com teses recentes sobre o Bolsa Família. | Busca de literatura (`buscador-artigos`): José Paulo Netto, Marilda Iamamoto (?), teses UFRJ/UERJ sobre o PBF. **19/11, na versão `dissertação_sugestao_banca/`:** entrou Gonçalves, Barreto e Martins (2024), do Serviço Social da UFF Campos, sobre a trajetória do Bolsa Família, em 4.1.1, 6.3.1 e 6.4.1. Seguem faltando as teses | 🔄 |

### E.3 Capítulo 3 (Sustentabilidade social)

| # | Tempo | Apontamento | Proposta | Status |
|---|---|---|---|---|
| E10 | 0:15:11–0:17:28 | É o capítulo que precisa de **maior precisão conceitual**. A sustentabilidade social contra-hegemônica é uma categoria dialética ou uma categoria construída pela própria pesquisa a partir do referencial? Se for construída, ótimo, mas isso tem de ser dito. | Declarar explicitamente o estatuto da categoria | ⬜ |
| E11 | 0:17:28–0:17:53 | Demonstrar **como se passa das categorias** trabalho, necessidades humanas, emancipação e formação omnilateral **para** a sustentabilidade social. | Seção de mediação conceitual no Cap. 3 | ⬜ |
| E12 | 0:18:09–0:19:55 | **Retorno social** também precisa de crítica categorial. Risco: a definição da categoria já contém a conclusão (a de que a educação integral daria mais retorno que a transferência de renda), e isso aparece na introdução. | Revisar a introdução e o Cap. 3; ligado ao E1 | ⬜ |
| E13 | 0:20:05–0:20:44 | Fundar a discussão em como as políticas atuam na **reprodução social**, nas **formas de dominação de classe** e nas **necessidades humanas**. A transferência de renda tem caráter de preservação da vida e de **reprodução da força de trabalho**. | Considerações finais e 6.5 | ⬜ |
| E14 | 0:20:52–0:21:31 | Questão de **ordenamento** no Cap. 3 envolvendo o Estado de bem-estar (provavelmente a ordem de apresentação dos polos). | Confirmar o que ele quis dizer (texto escrito) | ⏳ |
| E15 | 0:21:45–0:23:48 | **Não tratar tudo como neoliberalismo.** Explicar o que é o Estado social e o que o neoliberalismo fez com ele. Indicações: **Robert Castel**, *As metamorfoses da questão social* (desconstrução da sociedade salarial), e **David Harvey**, *O neoliberalismo: história e implicações* (no áudio, "dentro de Harvard"). | Obter os PDFs; matizar o polo neoliberal. **28/10, versão nova:** 6.4.1 matizada com Castel via resenha de Ferreira (2007, p. 142-144), situando Castel no polo do Estado de bem-estar como reconstrução histórica. Faltam o livro de Castel e Harvey. **09/11, na versão `dissertação_sugestao_banca/`:** conceitos de Castel fundamentados em 2.2 com Nardi (2003, p. 38-52) e Ferreira (2007, p. 142-143), respondendo ao "o que é o Estado social e o que o neoliberalismo fez com ele"; aplicação ao BF em 6.4.1. **18/11:** sem acesso ao livro, Castel passa a ser citado só pelos artigos: entraram Brandão (2002; pré-proteção e "zona da assistência" no Brasil), Diógenes (2012; crítica marxista da coesão social, que também serve a E6) e Fabrício Maciel (2019; não-filiação e dupla precarização), em 2.2 e 6.4.1. Segue faltando Harvey | 🔄 |
| E16 | 0:24:07–0:24:44 | Reforçar que as duas políticas **não são alternativas concorrentes**. | Converge com o comentário escrito das p. 14 e 47 (item C2) **18/11/2026, decisão do orientador:** aprovou alterar problema, objetivos e hipótese conforme a banca, desde que a análise dos gastos seja mantida de alguma forma. A versão `dissertação_sugestao_banca/` já aplica a mudança; falta conferir se os gastos ficaram visíveis o bastante (problema, título, objetivo (b), 6.2.3). | 🔄 |

### E.4 Capítulo 4 (Bolsa Família e educação integral)

| # | Tempo | Apontamento | Proposta | Status |
|---|---|---|---|---|
| E17 | 0:25:03–0:26:34 | Aprofundar a **distância entre educação integral e formação omnilateral**. Onde estão os documentos que mostram que a política teve formação omnilateral na origem? Para sustentar a categoria, investigar o currículo, a organização do trabalho escolar e as condições docentes efetivamente oferecidas. | Cap. 4 e 6.4.2 | ⬜ |
| E18 | 0:27:00–0:28:21 | Mostrar os **trechos do currículo** sobre projeto de vida, empreendedorismo e educação financeira, e ligá-los aos **aparelhos privados de hegemonia**. Indicou uma **tese** sobre a implementação de programa semelhante em São Paulo (protagonismo, empreendedorismo, "o jovem é aquilo que escolhe ser"); autor e instituição ininteligíveis no áudio. Trazer algo mais empírico. | **Tese identificada (25/09):** "Museu do Rapaz" = **Musiau**: MUSIAU, Paulo Malicka. *Escola do Novo Tempo: o ensino de período integral no estado de Rondônia, uma parceria público-privada (de 2017 a 2022)*. Tese (Doutorado em Educação), Unisinos, 2025. **Já citada no Cap. 6** (6.3.2 e 6.4.2). O pedido do examinador, portanto, é trazer os trechos do currículo (projeto de vida, empreendedorismo, educação financeira) como material empírico, junto de Musiau. A pista de Mauro Sala fica descartada. Em 27/10: material empírico localizado na Portaria SEDUC 1.861/2024 (ver E26). **28/10:** vínculo da Portaria com o aparelho privado documentado em Musiau: TGE como gestão do ICE (p. 56 e 126, com a "mensagem educativa de Norberto Odebrecht", ICE apud Musiau); quatro pilares, pedagogia da presença e educação interdimensional como temas do Caderno 2 do ICE (p. 62). Falta a educação financeira (Referencial Curricular de RO). **09/11, na versão `dissertação_sugestao_banca/`:** as evidências empíricas de Musiau entram de forma direta em 6.4.2, com o Quadro 4 (dez dimensões, página a página: adesão de 2016, ciclos de acompanhamento do ICE, gestão por metas e ranking, avaliação semanal, protagonismo seletivo, Projeto de Vida, trabalho docente) e falas dos entrevistados como *apud* (Professor E, p. 127; Professor D, p. 108 e 116; Professora C, p. 108). Contraprova e alcance (Ensino Médio, 2017-2022) declarados. **11/11:** trechos curriculares incluídos em 6.4.2: Portaria SEDUC nº 3.037/2022 (empreendedorismo como eixo, p. 7 e 9; Projeto de Vida e "postura empreendedora", p. 13; educação financeira no Pós-Médio, p. 16; Avaliação Semanal de 240 aulas na matriz do tempo integral, p. 22) e Referencial Curricular do EM de RO, 2021 (p. 35, 243, 620). Os documentos não nomeiam o ICE; o texto fala em convergência de vocabulário | ✅ |
| E19 | 0:28:27–0:28:47 | Síntese do examinador: a transferência de renda, à luz da crítica de Marx, não visa à emancipação e acomoda as desigualdades; a educação integral é uma política desenhada por aparelhos privados de hegemonia. | Referência para 6.4 e considerações finais. **09/11, na versão `dissertação_sugestao_banca/`:** é a linha do "limite comum" em 7.1 (a renda acomoda; a educação integral, desenhada por aparelhos privados, converte a desigualdade em responsabilidade individual) | 🔄 |

### E.5 Capítulo 5 (Percurso metodológico)

| # | Tempo | Apontamento | Proposta | Status |
|---|---|---|---|---|
| E20 | 0:29:07–0:31:19 | **Principal sugestão para o capítulo:** transformar as categorias em **dimensões observáveis**, com um **quadro metodológico** (categoria, definição, indicador, fonte). Ampliar a base: recursos, beneficiários, matrículas, gasto por aluno na escola integral, estabilidade do financiamento, implementação, atores, condições de vida, acesso e permanência, concepções de pobreza, educação, Estado e direitos nas leis. Dizer quais bases foram usadas. | Feito (25/09): nova subseção 5.3.3 com o **Quadro 2** (mediação → dimensão observável → indicador e fonte para cada política → onde se analisa → situação da coleta), apresentado como síntese a posteriori e não como matriz aplicada de antemão (Maciel, 2023, p. 19). Coluna Situação sai na versão final. A seção 5.3.1 foi alinhada às fontes efetivamente usadas (sai DATASUS, SIOPE, RIS, Ipea, TCE; entram MI Social, Censo Escolar 2025, Censo 2022, LAI/SEDUC, SAERO e Musiau). Novas referências: Brasil (2026a, MI Social; VIS Data passa a 2026b), INEP (2026), IBGE (2023). Verificador ABNT: OK | ✅ |

### E.6 Capítulo 6 (Resultados)

| # | Tempo | Apontamento | Proposta | Status |
|---|---|---|---|---|
| E21 | 0:32:06–0:32:35 | As mediações estão **organizadas formalmente**, mas precisam de **mais densidade empírica**. | Ver E22 a E26 | ⬜ |
| E22 | 0:32:40–0:33:09 | **Documentos do Bolsa Família:** não só a legislação, mas o projeto e seus objetivos, lidos à luz do referencial crítico. | Coleta de documentos do PBF | ⬜ |
| E23 | 0:33:20–0:34:44 | A mediação econômica é a mais desenvolvida. **O Gráfico 4 é incompreensível.** Incluir por município: população, famílias no CadÚnico, famílias beneficiárias, cobertura, valor transferido e **indicadores de pobreza**. | Converge com B1 e C1. **09/11, na versão `dissertação_sugestao_banca/`:** suprimidos de 6.2.1 a Tabela 3 (Porto Velho, cinco e dez maiores) e o Gráfico 4 (dez maiores); a série dos 52 municípios segue no Apêndice A. Falta a tabela municipal com população, CadÚnico e cobertura | 🔄 |
| E24 | 0:34:44–0:35:04 | Para a educação integral: investimento, matrículas, escolas, **gasto por aluno**, profissionais, condições de trabalho, acesso e permanência. | Ampliar 6.2.2. **18/11/2026:** pedida por e-mail à SEGEP (cgrh@segep.ro.gov.br) a folha das gratificações da educação integral, de 2019 a 2025, agregada por rubrica e por mês (valor, número de servidores, função, escola e fonte), para separar a GIEI (LC 1.214/2023) da gratificação da Escola do Novo Tempo (LC 940/2017) e calcular o gasto com profissionais. Aguardando resposta. Na mesma data, a 6.2.3 (versão da banca) ganhou a Tabela 9, com o gasto específico por estudante em tempo integral de 2019 a 2025 (matrículas do Censo Escolar nas 20 escolas da rede): de cerca de R$ 2 mil até 2023 para R$ 1.139 em 2025. Falta a folha para refazer o numerador. | 🔄 |
| E25 | 0:35:10–0:36:21 | **Mediação política:** além do desenho institucional, analisar acordos, interesses, **relações de força** e participação. Cautela ao classificar o Bolsa Família como neoliberal: é neoliberal, social-democrata ou outra coisa? | Reforçar 6.3; matizar a classificação. **28/10, versão nova:** classificação matizada em 6.4.1 (BF como "terreno ambíguo", ver E15). Correlações de força em 6.3 seguem pendentes | 🔄 |
| E26 | 0:36:21–0:37:48 | **Mediação ideológica:** o currículo do projeto de vida, a educação financeira da reforma do ensino médio e os materiais de formação são ideologia materializada. Dar materialidade a cada mediação: o econômico com dados, o político com as correlações de força, o ideológico com os documentos. | Estrutura proposta em 27/10 (`proposta-bloco4-mediacao-ideologica.md`): leitura da Portaria SEDUC 1.861/2024 (definições de Projeto de Vida e Protagonismo, peso na matriz, avaliação por comportamentos, vocabulário do modelo) + Lopes, Braggio e Silva, Demogalski e Silva. **Redigido em 28/10 na versão `qualificacao/versao-2026-10-28/`** (6.4.2, dez parágrafos; 6.3.2, dois; 6.4.1, dois), levado aos `capitulos/` da raiz no mesmo dia (originais guardados em `versao-2026-10-28/_raiz-anterior-2026-09-25/`). Revisão de texto aplicada no mesmo dia (ver `LEIA-ME.md` da versão). Pendência TGE/educação interdimensional → ICE resolvida com Musiau (ver E18). Falta o Referencial Curricular de RO para a educação financeira. **11/11, na versão `dissertação_sugestao_banca/`:** Referencial e Portaria nº 3.037/2022 incorporados em 6.4.2 (ver E18). Fica pendente só o exame dos materiais didáticos de Projeto de Vida. **19/11:** cadernos do professor de Projeto de Vida do 1º e do 3º ano (SEDUC, 2026) examinados em 6.4.2: dimensão profissional voltada a empreender, bimestre "Projeto de vida para empreender", orientação que converte a desigualdade em ajuste individual (p. 98) e, como contraprova, textos críticos sobre desigualdade e precarização. Falta só a observação da prática em sala | ✅ |
| E27 | 0:37:56–0:38:31 | Fica em aberto como **demonstrar o retorno social**. Aparecem com menos força: condições de vida, acesso, permanência, trajetória escolar, efeitos sociais. | Ligado ao E1 e ao limite do estudo (5.4) | ⬜ |
| E28 | 0:41:00–0:41:16 | Mais **cautela no uso dos indicadores** sociais e educacionais. | Revisão de 6.2 e 6.4.2 | ⬜ |
| E29 | 0:41:23–0:43:02 | **Omnilateralidade:** o examinador duvida que ela exista fora do plano ideal, dada a divisão social do trabalho; a **politecnia** talvez seja mais próxima. Recomenda manter a perspectiva crítica, mas desenvolver o conceito com cuidado. | Precisar o conceito (Cap. 3 e 4) | ⬜ |

### Fecho

O examinador elogiou o trabalho por buscar criar, enfrentar os problemas de pesquisa e interpretá-los de forma criativa (0:43:29).

## F. Leituras indicadas pela banca

Na pasta `literatura/indicacoes-banca/` (acesso aberto, baixados em 25/09/2026):

| Obra | Serve a | Status |
|---|---|---|
| Lopes (2024), *Ensino médio: criando um projeto moral para gerenciar o futuro dos jovens*, Cadernos de Pesquisa, v. 54 | E18, E26 | ✅ lido e fichado (27/10). Incorporado (28/10) em 6.4.2 (p. 5, 8, 15), com páginas conferidas no PDF. A ideia da p. 6 é de Macedo e Silva (2022) e entra como *apud* |
| Braggio e Silva (2023), *O projeto de vida no Novo Ensino Médio*, RIAEE, v. 18 | E18, E26 | ✅ lido e fichado (27/10). Incorporado (28/10) em 6.4.2 (p. 13, 14, 16, 17); título confirmado |
| Demogalski e Silva (2023), *O Instituto Ayrton Senna e a reforma do ensino médio: uma análise dos materiais produzidos para o Ensino Médio Integral de Tempo Integral (EMITI) em Santa Catarina*, Revista Exitus, v. 13, p. 1-22 (a autoria é Demogalski e depois Silva; o nome do arquivo inverte a ordem) | E18, E26 | ✅ lido e fichado (27/10). Incorporado (28/10) em 6.4.2 (p. 13, 15, 20), com páginas e título completo conferidos no PDF |
| Silva e Jacomini (2018), *Relação público-privado na educação: produção acadêmica sobre o Instituto Ayrton Senna*, Rev. Diálogo Educacional, v. 18, n. 58, p. 922-948 (a autoria é Silva, F. X., e depois Jacomini; o nome do arquivo inverte a ordem) | E5, E17, E26 | ✅ lido e incorporado (28/10): 6.3.2 (p. 935) e 6.4.2 (p. 931) |
| Ferreira (2007), resenha de Castel, *As metamorfoses da questão social*, Educativa, v. 10, n. 1, p. 141-144 (arquivo `seer,+180-614-1-CE.pdf`) | E15 | ✅ incorporado (28/10) em 6.4.1, com Castel *apud*; o livro continua a obter |

Livros sem acesso aberto (comprar ou buscar na biblioteca): Azevedo, *A educação como política pública* (E7); Castel, *As metamorfoses da questão social* (E15); Harvey, *O neoliberalismo: história e implicações* (E15); Behring e Boschetti, *Política social: fundamentos e história* (E9). Netto (2001), "Cinco notas a propósito da 'questão social'", *Temporalis* n. 3 (E9): procurar no site da ABEPSS.

Em aberto: as teses recentes do Serviço Social do Rio sobre o Bolsa Família (E9). A tese indicada no E18, que o examinador descreveu como estudo de um programa de São Paulo, foi identificada em 25/09: é Musiau (2025), sobre a Escola do Novo Tempo em Rondônia, já citada no Cap. 6.
