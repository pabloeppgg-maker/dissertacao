<!-- Autoria: João Pablo | Status: em redação (iniciado em 23/07/2026) -->
<!-- Cap. 6 — Conceitos analíticos (6.1, vindos do antigo 5.4 por decisão do orientador em 07/09/2026) e resultados organizados pelas três mediações. -->
<!-- Recorte 2019–2025. Série consolidada de transferência de renda federal em 3 fases, toda do VIS Data 3/SAGI-MDS: Bolsa Família + Auxílio Brasil (nov/2021–fev/2023). Deflação IPCA base dez/2025 (IBGE, SIDRA t1737 v2266). Lacuna assumida: Auxílio Emergencial (abr/2020–out/2021), não coberto. Gráfico 2 em Dados pesquisa/graficos_bf/08_serie_consolidada_valor_medio.png. -->
<!-- 6.2.2: empenhos da UG 160001 (SEDUC) no Portal da Transparência/RO, 2019-2025, deflacionados pelo IPCA mês a mês pela dataNE, base dez/2025. Gasto identificado por dicionário sobre o histórico das notas (a educação integral não tem ação orçamentária própria a partir de 2024; a série agrega PENT e PEI, ver 6.2.2), validado por amostra estratificada de 260 registros: precisão 91,9% [IC95% 86,9-96,0]; furo medido 3,9%. Distinção NÚCLEO (gasto próprio do programa) x ESCOLA (repasse ordinário a unidades do programa), regra aferida em 96,3% de concordância por valor. Regra única em regra_pei.py (importada pelos demais scripts) — inclui as 8 NE de aquisição para a rede estadual excluídas nominalmente, revisadas uma a uma na lista completa dos empenhos de capital do núcleo. Scripts: regra_pei.py, serie_pei_deflacionada.py, validacao_*.py, grafico_pei_composicao.py. Dados em Dados pesquisa/serie_pei_real_dez2025.csv. -->

# 6 AS TRÊS MEDIAÇÕES: BOLSA FAMÍLIA E EDUCAÇÃO INTEGRAL EM RONDÔNIA

## 6.1 Conceitos analíticos: as mediações
A análise comparativa será organizada em torno de três conceitos, formulados como mediações no sentido do método histórico-crítico. Como adverte Maciel (2023, p. 19), o materialismo histórico-dialético não constrói um sistema conceitual a priori para aplicá-lo mecanicamente ao real, recurso próprio do estruturalismo; as categorias de análise não são dadas de antemão, mas emergem da articulação entre o referencial teórico e o que se observa nas fontes. É nesse sentido que as três mediações desta pesquisa se constituem: não como molduras fixas, mas como sínteses parciais dessa articulação. Cury (2000, p. 24) esclarece que a mediação é a categoria que permite articular o particular ao universal sem anular nenhum dos dois. Netto (2011, p. 55-57), por sua vez, denomina totalidade, contradição e mediação as categorias nucleares da concepção teórico-metodológica de Marx, lembrando que as relações entre os processos sociais nunca são diretas: são mediadas pelos distintos níveis de complexidade e pela estrutura peculiar de cada totalidade (Netto, 2011, p. 57).
### 6.1.1 A mediação econômica
A primeira mediação examina a materialidade orçamentária de cada política: o volume de recursos executados em Rondônia ao longo do período, em valores absolutos e relativos, deflacionados pelo IPCA; a regularidade do financiamento; a relação entre o volume de recursos e o número de beneficiários ou estudantes atendidos; e a distribuição territorial entre os municípios. A pergunta orientadora é: quanto o Estado efetivamente destina a cada política, e o que isso revela sobre suas prioridades materiais? Trata-se, aqui, de cotejar o valor destinado à manutenção da vida, no caso do Bolsa Família, e o valor destinado à formação dos sujeitos, no caso da educação integral, sem tomá-los como grandezas equivalentes.
### 6.1.2 A mediação política
A segunda mediação examina os arranjos institucionais de cada política: sua estrutura formal, seus mecanismos de governança, suas condicionalidades ou critérios de adesão e as correlações de força que se expressam em seu desenho. No Bolsa Família, isso inclui as condicionalidades de educação e saúde, o papel do Cadastro Único como instrumento de focalização e a relação entre União e municípios. Na educação integral, inclui os critérios de adesão das escolas, a gratificação de incentivo, a relação entre SEDUC e Coordenadorias Regionais de Educação e a regulação da carga horária e da matriz curricular. Essa mediação mobiliza Souza (2006), sobre tipologias de políticas públicas, e Lima e D'Ascenzi (2013), sobre implementação, e permite perguntar: que arranjos de poder se materializam em cada política, e quem participa de sua gestão?
### 6.1.3 A mediação ideológica
A terceira mediação examina qual concepção de sustentabilidade social se encontra implícita ou explícita em cada política. Conforme se discutiu no capítulo teórico, ao menos três concepções disputam o sentido desse conceito: a neoliberal, centrada na autonomia individual e na formação de capital humano; a do Estado de bem-estar, centrada na inclusão social por meio de direitos universais; e a contra-hegemônica, centrada na capacidade de manutenção satisfatória das necessidades básicas, desdobradas em reprodução material, biológica e simbólica. A pergunta aqui é: qual dessas concepções cada política materializa em seu desenho, e o que isso revela sobre o projeto de sociedade subjacente à ação do Estado?
Essas três mediações não serão tratadas isoladamente. No momento da exposição dos resultados, pretende-se articulá-las, mostrando como as dimensões econômica, política e ideológica se condicionam mutuamente. Importa observar que a comparação não opera por equivalência: o Bolsa Família é transferência de renda com condicionalidades; a educação integral é ampliação de jornada com reorganização curricular. Compará-las não significa tratá-las como alternativas excludentes, mas examinar como cada uma se posiciona diante da reprodução intergeracional das desigualdades: o Bolsa Família atua sobre a privação imediata por meio da renda; a educação integral atua, em sua formulação mais ambiciosa, sobre as condições de formação dos sujeitos.

## 6.2 A mediação econômica

A primeira mediação examina a materialidade orçamentária de cada política. Trata-se de perguntar, conforme anunciado na seção anterior, quanto o Estado efetivamente destina a cada uma e o que esse volume revela sobre suas prioridades materiais. Os dados quantitativos aqui mobilizados não constituem, todavia, um fim em si: são o momento empírico do percurso dialético, expressão material de relações sociais que só se tornam inteligíveis quando remetidas às mediações política e ideológica examinadas nas seções seguintes.

### 6.2.1 O custo da política federal de transferência de renda pelo Bolsa Família em Rondônia (2019–2025)

Os dados de custo foram extraídos do painel VIS Data 3, da Secretaria de Avaliação, Gestão da Informação e Cadastro Único (SAGI), do então Ministério do Desenvolvimento e Assistência Social, Família e Combate à Fome, que disponibiliza tanto a série do Bolsa Família quanto a do Auxílio Brasil, programa que substituiu aquele entre novembro de 2021 e fevereiro de 2023 (Brasil, 2026b). Os dados cobrem a totalidade dos 52 municípios do Estado, em série mensal. Os valores nominais foram deflacionados pelo Índice Nacional de Preços ao Consumidor Amplo (IPCA), do IBGE (IBGE, 2026), e são apresentados em reais de dezembro de 2025.

Trata-se, na verdade, de uma única política federal de transferência de renda examinada em três fases sucessivas: o Bolsa Família até 2021, o Auxílio Brasil entre novembro de 2021 e fevereiro de 2023, e o Bolsa Família recriado a partir de março de 2023. Tomá-las como série consolidada, e não como programas estanques, é a leitura fiel ao objeto, pois a mesma população beneficiária transita de um desenho ao outro sem solução de continuidade. A única lacuna remanescente refere-se ao Auxílio Emergencial da pandemia, programa emergencial distinto, não captado por nenhuma das duas bases e assumido, aqui, como limite explícito do estudo.

A Tabela 1 reúne a série anual consolidada no recorte da pesquisa. Ela permite acompanhar, simultaneamente, as três grandezas que compõem a materialidade da política: quantas famílias o Estado alcança, quanto transfere no conjunto do exercício e quanto cabe, em média, a cada família.

**Tabela 1 — Transferência de renda federal em Rondônia: cobertura, volume e valor médio (2019–2025, em R$ de dezembro de 2025)**

| Ano | Famílias atendidas por mês | Valor real transferido | Valor médio real por família |
|---|---|---|---|
| 2019 | 77.406 | R$ 202,8 milhões | R$ 218 |
| 2020 | 80.247 | R$ 58,6 milhões | R$ 61 |
| 2021 | 84.097 | R$ 125,0 milhões | R$ 124 |
| 2022 | 111.978 | R$ 607,6 milhões | R$ 452 |
| 2023 | 126.963 | R$ 1,147 bilhão | R$ 753 |
| 2024 | 130.095 | R$ 1,144 bilhão | R$ 733 |
| 2025 | 131.168 | R$ 1,079 bilhão | R$ 686 |

Fonte: elaboração própria a partir do painel VIS Data 3/SAGI-MDS (Bolsa Família) e da base do Auxílio Brasil; deflação pelo IPCA (IBGE), reais de dezembro de 2025.

Nota: o número de famílias é a média mensal do exercício, e o valor médio é ponderado pelo total transferido, e não a média das médias municipais. Os exercícios de 2020 e 2021 estão sob a lacuna do Auxílio Emergencial descrita adiante: os valores existem nos registros, mas subestimam a transferência efetivamente recebida pelas famílias no período.

O Gráfico 1 dá forma visual às duas grandezas absolutas da tabela, o volume real transferido e a cobertura, e já deixa ver que uma cresce em ritmo muito distinto da outra, ponto que será decomposto adiante.

**Gráfico 1 — Valor real transferido e famílias atendidas pela política federal de transferência de renda em Rondônia, por ano (2019–2025, em R$ de dezembro de 2025)**

![Valor real anual transferido, em milhões de reais, e número médio mensal de famílias atendidas pela transferência de renda federal em Rondônia entre 2019 e 2025](../Dados%20pesquisa/graficos_bf/11_volume_anual_e_familias.png)

Fonte: elaboração própria a partir do painel VIS Data 3/SAGI-MDS (Bolsa Família) e da base do Auxílio Brasil; deflação pelo IPCA (IBGE), reais de dezembro de 2025.

No exercício de 2019, tomado como referência do desenho anterior, o Bolsa Família repassou às famílias rondonienses cerca de R$ 202,8 milhões, atendendo em média 77,4 mil famílias por mês, com benefício médio de R$ 218 por família. Esse nível exprime a lógica do programa em sua configuração original: uma transferência de renda de baixo valor unitário, ainda que de larga cobertura, coerente com a concepção de focalização na extrema pobreza que presidiu sua formulação. A evolução do benefício médio real ao longo de todo o recorte, com suas três fases, está representada no Gráfico 2.

**Gráfico 2 — Valor médio real por família da transferência de renda federal em Rondônia, por fase institucional (2019–2025, em R$ de dezembro de 2025)**

![Valor médio real por família da transferência de renda federal em Rondônia, 2019–2025](../Dados%20pesquisa/graficos_bf/08_serie_consolidada_valor_medio.png)

Fonte: elaboração própria a partir do VIS Data 3/SAGI-MDS (Bolsa Família e Auxílio Brasil); deflação pelo IPCA (IBGE), reais de dezembro de 2025.

A leitura do gráfico exige uma advertência. Entre abril de 2020 e outubro de 2021, os valores registrados sob a rubrica do Bolsa Família despencam a montantes residuais, entre R$ 6 e R$ 51 por família, enquanto o número de famílias cadastradas permanece estável. Seria empiricamente correto, mas analiticamente falso, ler essa queda como recuo do apoio do Estado às famílias pobres. Durante a pandemia, as mesmas famílias passaram a receber o Auxílio Emergencial, de valor muito superior, e o benefício do Bolsa Família foi, para elas, suspenso ou residualizado. A transferência não caiu; migrou para outra rubrica, que a base do programa não registra. É por isso que esse intervalo aparece no gráfico como linha tracejada, sinalizando um trecho em que o dado disponível subestima o que o Estado de fato transferiu.

Aqui se manifesta a exigência metodológica de não tomar o dado quantitativo como conclusão isolada. Como argumenta Frigotto (2010, p. 82), na perspectiva dialética a quantidade é uma qualidade, e o número só adquire sentido quando subordinado à compreensão da totalidade. O dado bruto, isolado, indicaria um colapso do programa; recolocado em seu movimento histórico, revela a permanência do público beneficiário sob sucessivas roupagens institucionais da política de transferência de renda. A descontinuidade da série é, ela mesma, o dado, e o que ela informa é a instabilidade do desenho federal, não a retração do gasto social.

Superada a lacuna, a série consolidada revela um ponto de inflexão preciso. O Auxílio Brasil, iniciado em novembro de 2021, pagava então cerca de R$ 234 por família, valor próximo ao do antigo Bolsa Família. Entre junho e agosto de 2022, contudo, o benefício médio real saltou de cerca de R$ 205 para cerca de R$ 690, com a fixação de um piso de R$ 600, ao mesmo tempo em que a cobertura no Estado se ampliava de aproximadamente 84 mil para 127 mil famílias. A elevação substantiva do valor da transferência, portanto, não se deu com a recriação do Bolsa Família em 2023, mas em agosto de 2022, no interior do Auxílio Brasil e em pleno ano eleitoral.

Esse deslocamento é justamente o que a leitura por anos fechados tenderia a apagar. A média anual de 2022, de R$ 452 por família e R$ 607,6 milhões repassados no Estado, sintetiza um ano que começou em cerca de R$ 205 e terminou acima de R$ 680. Tomado isoladamente, o valor médio anual ocultaria o momento decisivo, o que reafirma a exigência de subordinar o dado à leitura de seu movimento.

O Bolsa Família recriado, em 2023, herdou e consolidou esse patamar. Ainda em valores de dezembro de 2025, o programa repassou cerca de R$ 1,15 bilhão no período de março a dezembro de 2023, R$ 1,14 bilhão em 2024 e R$ 1,08 bilhão em 2025, com benefício médio de R$ 753, R$ 733 e R$ 686 por família, respectivamente. O confronto entre o desenho de 2019 e o atual, em reais constantes, dimensiona a mudança acumulada: o benefício médio real por família passou de R$ 218, em 2019, para R$ 733, em 2024, aumento de 236%; a cobertura cresceu de 77,4 mil para 130,1 mil famílias, expansão de 68%; e o custo real da política quintuplicou, alcançando cerca de 5,6 vezes o valor de 2019.

Convém decompor esse crescimento, porque suas duas parcelas têm pesos muito distintos. O Gráfico 3 põe as três grandezas da Tabela 1 num mesmo índice, com 2019 igual a 100, o que torna comparável o que os valores absolutos mantêm separado.

**Gráfico 3 — Decomposição do crescimento da transferência de renda federal em Rondônia: volume, valor médio e cobertura (2019–2025, índice 2019 = 100)**

![Índice do valor real total, do valor médio por família e do número de famílias atendidas pela transferência de renda federal em Rondônia entre 2019 e 2025, com base 2019 igual a 100](../Dados%20pesquisa/graficos_bf/09_indice_cobertura_e_valor.png)

Fonte: elaboração própria a partir do painel VIS Data 3/SAGI-MDS e da base do Auxílio Brasil; deflação pelo IPCA (IBGE), reais de dezembro de 2025.

Nota: cada série é dividida pelo seu próprio valor de 2019 e multiplicada por 100. O índice 200 indica o dobro do nível de 2019; o índice 532, 5,3 vezes esse nível. As duas séries de valor ficam abaixo de 100 em 2020 e 2021 porque, no período do Auxílio Emergencial, a base do programa não registra a transferência efetivamente paga.

O afastamento entre as curvas é o dado. O volume real transferido chega a 532 em 2025, e o valor médio por família, a 314, enquanto a cobertura alcança apenas 169. Dito de outro modo, o Estado passou a gastar cinco vezes mais em termos reais, mas atende menos do que o dobro das famílias de 2019. O crescimento do dispêndio deve-se, em sua maior parte, à elevação do que cabe a cada família, e não à incorporação de novos beneficiários.

O achado qualifica a leitura da política. Uma expansão de gasto pode significar tanto o alargamento do público protegido quanto o aprofundamento da proteção de quem já estava dentro. Aqui é predominantemente a segunda. A focalização, como critério de acesso, permanece: o programa elevou o piso de quem já era elegível sem alterar de modo correspondente a fronteira de quem entra. É uma inflexão de intensidade, não de abrangência, e essa distinção será decisiva quando se examinar, na mediação ideológica, a que concepção de sustentabilidade social a transferência responde.

Esse movimento não é apenas de magnitude, mas de concepção do próprio benefício. A transferência reconfigurada eleva de forma expressiva o valor unitário, aproximando-se de um piso mínimo por família e afastando-se do desenho de complementação marginal da renda que caracterizava o programa original. A materialidade orçamentária registra, portanto, uma inflexão na política federal de transferência de renda, cujo sentido, todavia, só se decidirá quando examinada a concepção de sustentabilidade social que a orienta.

A inflexão de intensidade tem, contudo, uma contrapartida de abrangência que só aparece quando as famílias atendidas são confrontadas com a carência que a política declara enfrentar. O Cadastro Único registra, por município e por mês, as famílias cuja renda per capita declarada as situa abaixo da linha de pobreza vigente. A Tabela 2 compara, em dezembro de cada ano, essas famílias com as atendidas pela transferência de renda.

**Tabela 2 — Famílias em situação de pobreza registradas no Cadastro Único e famílias atendidas pela transferência de renda federal em Rondônia (dezembro de cada ano, 2019–2025)**

| Ano | Linha de pobreza vigente (renda familiar per capita) | Famílias em pobreza, inclusive extrema pobreza | Famílias atendidas | Atendidas / em pobreza |
|---|---|---|---|---|
| 2019 | R$ 178 | 96.423 | 71.216 | 73,9% |
| 2020 | R$ 178 | 96.539 | 81.853 | 84,8% |
| 2021 | R$ 200 | 105.996 | 84.735 | 79,9% |
| 2022 | R$ 210 | 153.059 | 127.651 | 83,4% |
| 2023 | R$ 218 | 139.512 | 126.664 | 90,8% |
| 2024 | R$ 218 | 123.410 | 136.491 | 110,6% |
| 2025 | R$ 218 | 117.284 | 127.219 | 108,5% |

Fonte: elaboração própria a partir da Matriz de Informação Social e do painel VIS Data 3 da SAGI/MDS (Brasil, 2026a; 2026b); linhas de pobreza segundo Brasil (2018; 2021a; 2022; 2023a, art. 5º).

Nota: famílias em pobreza são as inscritas no Cadastro Único com renda familiar per capita declarada igual ou inferior à linha vigente em cada dezembro, que muda em 2021, 2022 e 2023; a série, por isso, não é estritamente homogênea. Linhas em valores nominais.

Entre 2019 e 2023, a proporção de famílias em pobreza registrada efetivamente atendidas sobe de 73,9% para 90,8%. A partir de 2024, ultrapassa 100%. O número não significa que a política atenda mais pobres do que existem. Significa que ela passou a manter famílias cuja renda superou a linha: a Lei nº 14.601/2023 conserva no programa, por até 24 meses e com metade do benefício, as famílias cuja renda per capita ultrapasse R$ 218, desde que não supere meio salário mínimo (Brasil, 2023a, art. 5º e 6º).

A leitura qualifica a conclusão anterior sem desfazê-la. Medida contra o público de 2019, a expansão foi sobretudo de intensidade. Medida contra a pobreza que o próprio Estado registra, foi também de abrangência, porque o programa passou a alcançar praticamente toda a carência cadastrada. A fronteira de acesso continuou definida pela renda; o que se ampliou foi o grau em que a política cobre o que ela mesma define como pobreza. No registro dos três polos, trata-se de uma universalização no interior da focalização, que aproxima a transferência de um piso de proteção do tipo bem-estar sem romper o critério de renda que a filia à gramática neoliberal.

Há aqui um limite do dado que é também um dado. O Cadastro Único não mede a pobreza da população, mas a pobreza que o Estado registra: a renda é declarada pela família e só existe para a política quando captada pelo cadastro. Em 2022, as famílias em pobreza registrada passam de 106 mil para 153 mil, no mesmo ano em que o total de famílias cadastradas no Estado sobe de 284 mil para 351 mil. O tamanho da carência oscila, assim, com a linha que a define e com o próprio cadastramento. A pobreza que a transferência de renda enfrenta é uma pobreza já mediada pelo Estado, o que remete ao papel do Cadastro Único examinado na mediação política (seção 6.3.1).

A distribuição territorial completa o quadro da mediação econômica. Para uma primeira aproximação empírica, as duas políticas foram medidas contra a mesma base de carência: as famílias em pobreza registradas no Cadastro Único por mil habitantes, em dezembro de 2025. Contra essa base, tomaram-se, nos 52 municípios, a cobertura da transferência de renda, em famílias beneficiárias por mil habitantes na média de 2025, e a oferta de tempo integral, pela proporção de matrículas em jornada integral na educação básica segundo o Censo Escolar de 2025 (INEP, 2026a). Cabe uma ressalva de método. O Censo registra toda matrícula em tempo integral, e não apenas a vinculada ao Programa de Educação Integral, de sorte que essa proporção é uma aproximação da presença territorial da educação integral. O Gráfico 4 representa as duas relações. A série municipal da transferência de renda, com famílias atendidas e valor real transferido nos 52 municípios, consta do Apêndice A (Tabela 15), e os indicadores de pobreza e de cobertura de cada município, do Apêndice B (Tabela 16).

**Gráfico 4 — Cobertura da transferência de renda e oferta de educação em tempo integral segundo a pobreza registrada no Cadastro Único, nos municípios de Rondônia (2025)**

![Dois gráficos de dispersão com os 52 municípios de Rondônia: à esquerda, famílias em pobreza no Cadastro Único por mil habitantes contra famílias beneficiárias da transferência de renda por mil habitantes, com forte associação positiva; à direita, as mesmas famílias em pobreza contra a proporção de matrículas em tempo integral, com fraca associação negativa](../dispersao_pobreza_politicas_ro.png)

Fonte: elaboração própria a partir da Matriz de Informação Social e do painel VIS Data 3 da SAGI/MDS (Brasil, 2026a; 2026b), dos microdados do Censo Escolar 2025 (INEP, 2026a) e da população residente do Censo Demográfico 2022 (IBGE, 2023).

Os dois painéis descrevem movimentos opostos. A transferência de renda acompanha a pobreza registrada quase ponto a ponto: o coeficiente de Pearson é de 0,97, o que era de esperar de uma política cuja porta de entrada é o próprio cadastro. A oferta de tempo integral segue sentido inverso: é menor onde a pobreza registrada é maior, associação que o coeficiente de Pearson estima em −0,29, significativo ao nível de 5%. O coeficiente de Spearman, de −0,25, não alcança esse nível, e a dispersão dos pontos é alta. Por isso o gráfico não traz reta ajustada: o dado indica uma tendência, não um modelo capaz de explicar a oferta de tempo integral pela pobreza.

A tendência se concentra no ensino médio, etapa em que o tempo integral estadual se organiza. Nele, o coeficiente de Pearson é de −0,31, significativo ao nível de 5%. No ensino fundamental, a associação desaparece (−0,11, sem significância). O número, isolado, nada conclui. Vale aqui a advertência já formulada nesta mediação: na perspectiva dialética a quantidade é uma qualidade, e o dado só adquire sentido quando subordinado à compreensão da totalidade (Frigotto, 2010, p. 82).

Recolocada nesse movimento, a tendência inversa informa algo sobre o modo como o Estado se distribui no território. A política que assegura a manutenção imediata da vida chega com mais força justamente onde a privação é maior, ao passo que a política de potencial formativo se faz menos presente nesses mesmos territórios. Reencontra-se, no plano espacial, o duplo caráter das desigualdades de que fala Maciel (2013, p. 74), que se reproduzem entre as regiões e no interior de cada uma delas. A sustentabilidade de sobrevivência recobre o Estado de modo mais homogêneo, enquanto a possibilidade emancipatória, ainda quando ofertada, distribui-se de maneira desigual e regressiva. Essa leitura permanece provisória, restrita à oferta e não ao investimento, e só se completará no confronto econômico entre as duas políticas, uma vez incorporados os dados do PEI.

A correlação resume a tendência, mas não mostra as grandezas, e a banca de qualificação pediu que elas aparecessem por município. A Tabela 3 as recupera. Os 52 municípios foram ordenados pela pobreza registrada por mil habitantes e reunidos em quatro grupos de 13. Para cada grupo, a tabela traz a população, as famílias inscritas no Cadastro Único e as em pobreza, a cobertura da transferência de renda, o valor real transferido e a oferta de tempo integral. Os valores de cada município constam do Apêndice B (Tabela 16).

**Tabela 3 — Pobreza registrada no Cadastro Único, transferência de renda federal e oferta de tempo integral nos municípios de Rondônia, por quartil de pobreza (2025)**

| Indicador | 1º quartil (maior pobreza) | 2º quartil | 3º quartil | 4º quartil (menor pobreza) | Rondônia |
|---|---|---|---|---|---|
| Em pobreza por mil hab. (faixa) | 79,7 a 153,2 | 62,6 a 77,6 | 48,9 a 60,3 | 21,6 a 48,3 | 21,6 a 153,2 |
| População em 2022 | 625.349 | 225.205 | 424.262 | 306.380 | 1.581.196 |
| Cadastradas por mil hab. | 261,8 | 234,8 | 210,3 | 183,0 | 228,9 |
| Em pobreza por mil hab. | 107,5 | 72,8 | 55,7 | 32,8 | 74,2 |
| Extrema pobreza / em pobreza | 57,6% | 53,6% | 44,6% | 32,4% | 52,2% |
| Atendidas por mil hab. | 111,8 | 83,2 | 67,5 | 45,2 | 83,0 |
| Atendidas / em pobreza | 104,0% | 114,3% | 121,4% | 137,7% | 111,8% |
| Valor real (R$ milhões) | 585,1 | 151,6 | 231,8 | 110,5 | 1.079,0 |
| Parte do valor transferido | 54,2% | 14,1% | 21,5% | 10,2% | 100,0% |
| Valor real por hab. (R$) | 936 | 673 | 546 | 361 | 682 |
| Tempo integral, educação básica | 4,0% | 8,7% | 7,4% | 6,8% | 6,0% |
| Tempo integral, ensino médio | 4,5% | 12,0% | 12,9% | 13,4% | 9,6% |

Fonte: elaboração própria a partir da Matriz de Informação Social e do painel VIS Data 3 da SAGI/MDS (Brasil, 2026a; 2026b), dos microdados do Censo Escolar 2025 (INEP, 2026a) e da população residente do Censo Demográfico 2022 (IBGE, 2023); deflação pelo IPCA (IBGE, 2026), reais de dezembro de 2025.

Nota: os 52 municípios foram ordenados pelas famílias em pobreza, inclusive extrema pobreza, registradas no Cadastro Único em dezembro de 2025 por mil habitantes, e divididos em quatro grupos de 13. Cadastradas são as famílias inscritas no Cadastro Único; atendidas, as beneficiárias da transferência; tempo integral, a proporção das matrículas em jornada integral. Os indicadores de cada grupo são razões entre somas, ponderadas, portanto, pela população. Famílias atendidas são a média mensal de 2025 e as em pobreza, o registro de dezembro, o que permite à razão entre elas passar de 100%. Porto Velho está no 1º quartil e reúne 460 mil dos seus 625 mil habitantes; sem a capital, o grupo tem 112,4% de famílias atendidas sobre as em pobreza e 5,0% das matrículas do ensino médio em tempo integral.

A tabela confirma o sentido dos coeficientes e acrescenta três informações. A primeira é a profundidade da carência. O grupo mais pobre não tem apenas mais famílias em pobreza, 107,5 por mil habitantes contra 32,8 no grupo menos pobre: nele, 57,6% dessas famílias estão em extrema pobreza, contra 32,4% no outro extremo. A desigualdade entre os municípios é de grau e também de intensidade.

A segunda diz respeito à transferência de renda. Ela é mais densa onde a pobreza é maior: 111,8 famílias atendidas por mil habitantes no grupo mais pobre, contra 45,2 no menos pobre, e R$ 936 por habitante contra R$ 361. O grupo mais pobre recebe 54,2% de tudo o que o programa transferiu no Estado em 2025. Mas a razão entre famílias atendidas e famílias em pobreza segue o sentido inverso, de 104,0% no grupo mais pobre a 137,7% no menos pobre. Onde a pobreza é maior, o programa cobre pouco mais do que a pobreza registrada; onde é menor, mantém proporcionalmente mais famílias acima da linha.

O dado é compatível com a regra de proteção da Lei nº 14.601/2023 (Brasil, 2023a, art. 5º e 6º), que conserva no programa as famílias cuja renda ultrapassa a linha, e a ultrapassagem é mais provável onde a pobreza é menos profunda. Mas a tabela não permite separar esse efeito de outros, como a defasagem entre a média do ano e o registro de dezembro. O que ela mostra é que a universalização no interior da focalização, descrita acima, não é homogênea no território.

A terceira informação é a mais relevante para a comparação. No grupo mais pobre, apenas 4,5% das matrículas do ensino médio estão em tempo integral, contra 12,0% a 13,4% nos outros três. A distância não é efeito da capital: sem Porto Velho, o grupo fica em 5,0%. Os municípios em que a transferência de renda é mais densa são os que menos oferecem jornada integral na etapa em que o programa estadual se organiza. Se a inter-relação suposta na hipótese existe, a renda que poderia sustentar a permanência do estudante na escola de tempo integral encontra menos escola de tempo integral justamente onde mais seria necessária. O indicador de pobreza, cabe repetir, é o do Cadastro Único, com as ressalvas já feitas, e a oferta medida pelo Censo não se restringe às escolas do programa.

Considerada isoladamente, a mediação econômica autoriza uma constatação e recusa uma conclusão. Autoriza afirmar que o Estado, por meio da política de transferência de renda, ampliou de forma real e substantiva os recursos destinados à manutenção imediata da vida das famílias mais pobres de Rondônia. Recusa, porém, decidir se esse esforço configura sustentabilidade social efetiva ou permanência na sustentabilidade de sobrevivência, pois essa é uma questão que o volume de recursos, por si, não responde. Para enfrentá-la, é preciso examinar os arranjos institucionais que conformam o programa e a concepção de sustentabilidade que nele se materializa, objeto das duas mediações seguintes.

### 6.2.2 O investimento na política estadual de educação integral em Rondônia (2019–2025)

Antes de medir, é preciso dizer o que se mede. O que o Estado de Rondônia mantém sob o nome de educação integral não é um programa, mas um conjunto de programas que se repartem por etapa de ensino e convivem na mesma rede, conforme reconstruído na seção 4.2.4. O Programa Escola do Novo Tempo, instituído em 2017, responde pelo Ensino Médio. O Programa de Educação Integral, instituído em 2023, responde pelos Anos Finais do Ensino Fundamental e também pelo Ensino Médio. A eles soma-se o Programa Escola em Tempo Integral, de fomento federal, ao qual o Estado aderiu em 2023.

A Gerência de Educação Integral da Secretaria de Estado da Educação, em resposta a pedido formulado com fundamento na Lei nº 12.527, de 2011, informa a composição atual dessa rede (Rondônia, 2026b). A Tabela 4 a reproduz.

**Tabela 4 — Rede estadual de educação integral em tempo integral em Rondônia, por programa (2026)**

| Vínculo da unidade | Escolas | Municípios | Etapa atendida |
|---|---|---|---|
| Apenas Programa de Educação Integral | 7 | 6 | Ensino Fundamental Anos Finais e, em cinco unidades, Ensino Médio |
| Programa de Educação Integral e Programa Escola do Novo Tempo | 5 | 5 | Anos Finais pelo primeiro, Ensino Médio pelo segundo |
| Apenas Programa Escola do Novo Tempo | 8 | 7 | Ensino Médio |
| **Total** | **20** | **13** | 5.407 estudantes |

Fonte: elaboração própria a partir da resposta da Gerência de Educação Integral da SEDUC/RO ao pedido de acesso à informação, de 11 de setembro de 2026.

Nota: a contagem de municípios não soma, porque sete municípios abrigam unidades de mais de um vínculo. Os 13 municípios alcançados correspondem a um quarto dos 52 do Estado.

Dois registros decorrem da tabela e importam à mediação econômica. O primeiro é a escala. Vinte escolas e 5.407 estudantes, em 13 dos 52 municípios, é o tamanho da política cuja materialidade orçamentária se examina a seguir, e esse tamanho deve ser tido presente quando se comparar o montante com o da transferência de renda, que alcança 131 mil famílias em todos os municípios do Estado.

O segundo é que a sobreposição entre os dois programas impede tratá-los separadamente. Em treze das vinte escolas o Programa Escola do Novo Tempo organiza o Ensino Médio, e em cinco delas convive, sob o mesmo teto, com o Programa de Educação Integral no Ensino Fundamental. Adota-se, por isso, a política estadual de educação integral como unidade de medida, e não cada programa isoladamente. A distinção entre eles é recuperada adiante, quando os dados permitirem, e a subseção mostra em que medida não permitem.
Os dados de investimento na política estadual de educação integral foram extraídos dos registros de execução orçamentária da Unidade Gestora 160001, correspondente à Secretaria de Estado da Educação, no Portal da Transparência do Estado de Rondônia (Rondônia, 2026a), para os exercícios de 2019 a 2025. O universo compreende 1,13 milhão de registros de movimentação de empenho. Adotou-se como medida o empenho líquido, isto é, o valor empenhado acrescido dos reforços e deduzidas as anulações, e os valores nominais foram deflacionados pelo IPCA, do IBGE, mês a mês pela data da nota de empenho, sendo apresentados em reais de dezembro de 2025, na mesma base da série examinada na seção anterior.

A identificação do gasto exigiu um procedimento que precisa ser explicitado, pois dele depende a interpretação dos resultados. A educação integral não dispõe de ação orçamentária própria ao longo de todo o recorte, e em nenhum momento o orçamento distingue os dois programas que a compõem. Entre 2019 e 2023, a política contou com projetos-atividade praticamente exclusivos, nos quais a quase totalidade dos empenhos a nomeia. A partir de 2024, com a reformulação da estrutura programática, essa exclusividade desaparece e o gasto passa a correr por ações genéricas de manutenção do ensino. Foi necessário, portanto, identificar os empenhos pelo histórico das notas, procedimento cuja confiabilidade não pode ser presumida e foi submetida a verificação.

A verificação consistiu em sorteio estratificado de 260 registros distintos, classificados individualmente quanto à pertinência ao programa. O procedimento estima em 91,9%, com intervalo de confiança de 95% entre 86,9% e 96,0%, a proporção do valor corretamente atribuída à política de educação integral. Uma varredura complementar do corpus mediu em 3,9% o gasto que o procedimento deixava escapar, decorrente da supressão de caracteres acentuados no próprio texto publicado pelo portal.

A verificação foi ainda estendida à totalidade dos empenhos de capital atribuídos ao programa, examinados um a um, por concentrarem valores altos em poucos registros. O exame revelou que o projeto-atividade do programa também abriga aquisições destinadas à rede estadual como um todo, a exemplo de mobiliário e equipamentos de informática para as unidades administrativas e educacionais da Secretaria. Oito notas de empenho nessa condição foram excluídas nominalmente da série, por não satisfazerem o critério adotado. Cabe registrar, por fim, o limite que nenhuma verificação supera: trata-se do custo orçamentariamente identificável do programa, não de seu custo total. A remuneração dos professores lotados nas escolas de tempo integral corre na folha geral da Secretaria e não é separável do conjunto da rede. Os registros de pagamento da gratificação aos professores da rede de tempo integral foram solicitados à Superintendência Estadual de Gestão de Pessoas (SEGEP) e não haviam sido disponibilizados até a conclusão desta versão. Quando o forem, permitirão aferir a parcela do gasto específico que corresponde à folha e confrontar, por fonte independente da execução orçamentária, a série construída a partir dos empenhos.

A verificação revelou, contudo, algo que a mera soma dos empenhos ocultava. O que se identifica sob a designação do programa reúne duas naturezas distintas de dispêndio. De um lado, o gasto que só existe porque o programa existe: a gratificação paga aos professores em regime de tempo integral, a formação continuada no modelo pedagógico, o material e o equipamento destinados às escolas participantes. De outro, os repasses ordinários da rede, como a alimentação escolar e os programas de apoio financeiro aos conselhos escolares, dirigidos a unidades que integram o programa, mas que as escolas receberiam igualmente se fossem de ensino regular.

A Figura 1 torna visível a composição dos dois agregados a partir do próprio texto das notas. No painel do gasto específico, o vocabulário é o da gratificação e do programa de 2017: "gratificação", "novo tempo" e "PENT" respondem, cada um, por mais de dois terços do valor, enquanto os termos do modelo pedagógico e das aquisições, como formação, equipamentos e mobiliário, ocupam a periferia. No painel do repasse ordinário, o que se vê é a linguagem da rede comum, "repasse", "alimentação escolar", "conselho escolar", PNAE, PROAFI e PEALE, ligada ao programa apenas pela sigla das escolas, EEEMTI.

**Figura 1 — Termos de maior peso financeiro nos históricos de empenho da política estadual de educação integral em Rondônia, por natureza do dispêndio (2019–2025)**

![Duas nuvens de palavras lado a lado. À esquerda, o gasto específico da política, dominado por gratificação, novo tempo e PENT. À direita, o repasse ordinário às escolas do programa, dominado por EEEMTI, repasse, alimentação escolar, conselho escolar, PNAE, PROAFI e PEALE](../Dados%20pesquisa/graficos_pei/nuvem_historicos_educacao_integral.png)

Fonte: elaboração própria a partir dos registros de execução orçamentária da UG 160001 (SEDUC/RO), Portal da Transparência do Estado de Rondônia, exercícios de 2019 a 2025.

Nota: o tamanho de cada termo é proporcional ao valor empenhado nas notas em que ele ocorre, em reais nominais, e não à sua frequência; cada termo conta uma vez por nota. Expressões consagradas foram tratadas como termo único. Nomes de escolas, de patronos e de municípios foram excluídos por identificarem o beneficiário, e não a natureza do gasto. Painel A: 585 notas, R$ 66,0 milhões; painel B: 1.158 notas, R$ 48,5 milhões.

A figura antecipa, em outro registro, o que a Tabela 8 medirá adiante: o gasto próprio da política é, em sua quase totalidade, a folha de gratificação do Ensino Médio em tempo integral. Trata-se de uma representação do texto das notas, e não de uma medida adicional. Seu valor é o de mostrar que a separação adotada na Tabela 5 corresponde a dois vocabulários distintos no próprio registro administrativo, e não a uma partição imposta pela pesquisa.

A distinção não é um refinamento técnico, mas uma exigência analítica. Tomar as duas naturezas como uma só equivale a imputar ao programa o custeio ordinário da escola pública, superestimando o esforço específico do Estado na política que se examina. Por essa razão, adota-se como medida principal o gasto específico do programa, e apresenta-se a leitura ampla como referência complementar, na Tabela 5 e no Gráfico 5.

**Tabela 5 — Investimento na política estadual de educação integral em Rondônia, por natureza do dispêndio (2019–2025, em R$ de dezembro de 2025)**

| Exercício | Gasto específico do programa | Repasse ordinário às escolas | Total | Gasto específico / total empenhado pela SEDUC |
|---|---|---|---|---|
| 2019 | R$ 9,88 milhões | R$ 1,70 milhão | R$ 11,58 milhões | 0,50% |
| 2020 | R$ 11,58 milhões | R$ 6,55 milhões | R$ 18,13 milhões | 0,58% |
| 2021 | R$ 12,93 milhões | R$ 10,32 milhões | R$ 23,24 milhões | 0,38% |
| 2022 | R$ 13,98 milhões | R$ 8,56 milhões | R$ 22,54 milhões | 0,43% |
| 2023 | R$ 12,76 milhões | R$ 8,43 milhões | R$ 21,19 milhões | 0,41% |
| 2024 | R$ 10,79 milhões | R$ 9,31 milhões | R$ 20,10 milhões | 0,30% |
| 2025 | R$ 6,75 milhões | R$ 10,69 milhões | R$ 17,45 milhões | 0,21% |

Fonte: elaboração própria a partir dos registros de execução orçamentária da UG 160001 (SEDUC/RO), Portal da Transparência do Estado de Rondônia; deflação pelo IPCA (IBGE), reais de dezembro de 2025.

**Gráfico 5 — Composição do investimento na política estadual de educação integral em Rondônia (2019–2025, em R$ de dezembro de 2025)**

![Composição do gasto com a política estadual de educação integral em Rondônia entre 2019 e 2025, distinguindo o gasto específico dos programas do repasse ordinário às escolas participantes](../Dados%20pesquisa/graficos_pei/composicao_gasto_pei_2019_2025.png)

Fonte: elaboração própria a partir dos registros de execução orçamentária da UG 160001 (SEDUC/RO); deflação pelo IPCA (IBGE), reais de dezembro de 2025.

O primeiro traço a reter é a ordem de grandeza. Em nenhum exercício do período o gasto específico com a educação integral alcançou 0,6% do total empenhado pela Secretaria de Estado da Educação. A política que o Estado apresenta como carro-chefe de sua atuação educacional move, em seu componente próprio, menos de seis décimos de um por cento do orçamento da pasta responsável por ela.

O segundo traço é o movimento. Entre 2019 e 2023 o investimento específico mantém-se num patamar relativamente estável, entre R$ 9,88 milhões e R$ 13,98 milhões, com máximo em 2022. A partir de 2024 esse patamar se rompe: o gasto cai para R$ 10,79 milhões e, em 2025, para R$ 6,75 milhões, retração real de 47,1% em relação a 2023. Em valores constantes, o Estado destinou ao programa, no último exercício examinado, cerca de dois terços do que lhe destinava em 2019, quando a educação em tempo integral ainda constituía experiência restrita ao Ensino Médio sob a Lei Complementar nº 940, de 10 de abril de 2017 (Rondônia, 2017). A participação no orçamento da Secretaria declina de modo mais contínuo, de 0,50% em 2019 para 0,21% em 2025.

O Gráfico 6 isola a última coluna da Tabela 5 e situa a inflexão em relação à lei que institucionalizou o programa.

**Gráfico 6 — Participação do gasto específico da política estadual de educação integral no total empenhado pela SEDUC (2019–2025)**

![Participação percentual do gasto específico da política estadual de educação integral no total empenhado pela Secretaria de Estado da Educação de Rondônia, por exercício, entre 2019 e 2025](../Dados%20pesquisa/graficos_pei/participacao_pei_seduc.png)

Fonte: elaboração própria a partir dos registros de execução orçamentária da UG 160001 (SEDUC/RO), Portal da Transparência do Estado de Rondônia; deflação pelo IPCA (IBGE), reais de dezembro de 2025.

O terceiro traço é a inversão de composição que a Tabela 5 registra e o Gráfico 5 evidencia. Enquanto o gasto específico recua, o repasse ordinário às escolas do programa cresce de R$ 1,70 milhão para R$ 10,69 milhões, movimento coerente com a ampliação do número de unidades participantes. A proporção entre os dois se inverte por completo: em 2019 o gasto próprio respondia por 85,3% do total identificado, ao passo que em 2025 é o repasse ordinário que responde por 61,3%. No último exercício, portanto, o Estado transfere às escolas do programa mais recursos a título de custeio comum da rede do que investe no que o programa tem de próprio.

O total, tomado sem distinção de natureza, oscilaria entre R$ 17 milhões e R$ 23 milhões e sugeriria uma trajetória de suave declínio. É essa aparência que a decomposição desfaz: o que sustenta o agregado nos últimos exercícios não é o investimento no programa, mas o custeio ordinário de uma rede que se ampliou.

Reencontra-se aqui a advertência já formulada nesta mediação. O dado agregado, tomado isoladamente, indicaria continuidade do esforço estatal; recolocado em seu movimento e decomposto segundo a natureza do dispêndio, revela o oposto. Vale a lição de que na perspectiva dialética a quantidade é uma qualidade, e o número só adquire sentido quando subordinado à compreensão da totalidade (Frigotto, 2010, p. 82). A totalidade, neste caso, é o descompasso entre a trajetória normativa do programa e sua trajetória orçamentária.

Esse descompasso se completa quando se examina a origem dos recursos. O portal publica, em cada nota, o código da fonte, e a leitura desse código pelas normas que o definem permite distinguir três origens: as transferências da União por meio do FNDE, os recursos do FUNDEB e o tesouro estadual. A distinção entre as duas primeiras importa, porque o FUNDEB é, em sua quase totalidade, repartição intraestadual de impostos e transferências de impostos; a complementação da União só aparece em códigos próprios, ausentes da série. A Tabela 6 apresenta o resultado.

**Tabela 6 — Origem do gasto próprio com a política estadual de educação integral em Rondônia (2019–2025, em R$ de dezembro de 2025)**

| Exercício | Federal (FNDE) | FUNDEB | Estadual (tesouro) | Total | Federal (%) |
|---|---|---|---|---|---|
| 2019 | R$ 8,97 milhões | R$ 0,76 milhão | R$ 0,16 milhão | R$ 9,88 milhões | 90,8 |
| 2020 | R$ 11,48 milhões | — | R$ 0,10 milhão | R$ 11,58 milhões | 99,1 |
| 2021 | R$ 8,85 milhões | R$ 3,36 milhões | R$ 0,71 milhão | R$ 12,93 milhões | 68,5 |
| 2022 | R$ 8,99 milhões | — | R$ 4,99 milhões | R$ 13,98 milhões | 64,3 |
| 2023 | R$ 8,02 milhões | — | R$ 4,74 milhões | R$ 12,76 milhões | 62,9 |
| 2024 | R$ 3,38 milhões | R$ 1,28 milhão | R$ 6,13 milhões | R$ 10,79 milhões | 31,4 |
| 2025 | R$ 2,14 milhões | — | R$ 4,61 milhões | R$ 6,75 milhões | 31,7 |

Fonte: elaboração própria a partir dos registros de execução orçamentária da UG 160001 (SEDUC/RO), Portal da Transparência do Estado de Rondônia (Rondônia, 2026a); classificação dos códigos de fonte pela Lei nº 4.337/2018 (Rondônia, 2018) e pela Portaria STN nº 710/2021 (Brasil, 2021c); deflação pelo IPCA (IBGE), reais de dezembro de 2025.

Nota: a coluna FUNDEB reúne os códigos 18 (2019–2022) e 540 (2023–2025), que registram a repartição intraestadual do fundo; nenhuma nota da série corre pelos códigos da complementação da União (541 a 543). O travessão indica ausência de nota na origem no exercício.

**Gráfico 7 — Composição do gasto próprio com a política estadual de educação integral segundo a origem da fonte (2019–2025, em R$ de dezembro de 2025)**

![Composição do gasto próprio com a política estadual de educação integral em Rondônia entre 2019 e 2025, segundo a origem federal, do FUNDEB ou do tesouro estadual da fonte de recurso](../Dados%20pesquisa/graficos_pei/origem_fonte_pei.png)

Fonte: elaboração própria a partir dos registros de execução orçamentária da UG 160001 (SEDUC/RO); deflação pelo IPCA (IBGE), reais de dezembro de 2025.

O que a decomposição revela é uma substituição de fonte dentro de um total que encolhe. Em 2019 e 2020, o gasto próprio da política era quase inteiramente federal, com 90,8% e 99,1% de participação do FNDE, complementados pelo FUNDEB no primeiro exercício. A inflexão ocorre em 2022, quando o tesouro estadual passa a cobrir R$ 4,99 milhões da gratificação docente pela fonte vinculada à manutenção e ao desenvolvimento do ensino, e a participação federal cai a 64,3%. Ela recua em seguida para 62,9%, em 2023, e para 31,4% e 31,7%, em 2024 e 2025. A retirada federal antecede, portanto, a Lei Complementar nº 1.214/2023, e o tesouro estadual passa a responder pela maior parte do custeio de uma política que a lei de 2023 se propunha a ampliar.

A leitura desse deslocamento exige cuidado. Poderia ser lido como estadualização virtuosa do programa, com o ente que o institui assumindo seu financiamento. Os valores absolutos desautorizam essa interpretação. O aporte do tesouro cresce de R$ 0,16 milhão, em 2019, para R$ 4,61 milhões, em 2025, mas o recuo federal no mesmo intervalo é de R$ 8,97 milhões para R$ 2,14 milhões, e o FUNDEB, presente em 2019, 2021 e 2024, não compensa a diferença em nenhum exercício. O estado assume parcela maior de um bolo que se reduziu, e não financia uma expansão.

Convém explicitar como a origem foi decidida, já que cerca de dois terços das notas de 2021 e 2022 não trazem o detalhamento da fonte. O portal registra a fonte por um código cuja estrutura a legislação orçamentária define. Até 2022, vale a Lei nº 4.337/2018, que fixou as diretrizes orçamentárias de 2019 (Rondônia, 2018). Seu artigo 5º, § 8º, define o primeiro dígito como grupo de destinação: 1 e 3 para recursos do Tesouro, 2 e 6 para recursos de outras fontes, do exercício corrente e de exercícios anteriores, respectivamente. O § 9º define os dois dígitos seguintes como especificação da fonte, entre elas 12, recursos destinados à manutenção e ao desenvolvimento do ensino, 18, recursos transferidos pelo FUNDEB, e 21, transferência de recursos do FNDE.

Os seis dígitos finais são o detalhamento da fonte, que a lei não regula, e é só ele que falta nas notas de 2021 e 2022: a fonte, transferência do FNDE, está informada. A partir de 2023, vigora a classificação padronizada pela Secretaria do Tesouro Nacional, em que 500 designa recursos não vinculados de impostos, 540 as transferências do FUNDEB relativas a impostos e 569 outras transferências do FNDE, precedidos do dígito que identifica o exercício do recurso (Brasil, 2021c, Anexos I e II). A leitura pelas normas elimina a indeterminação e evita tomar o código 18 por transferência federal, quando ele designa o FUNDEB.

Resta justificar a confiança no procedimento que identificou esse gasto. Como o programa não dispõe de ação orçamentária própria a partir de 2024, sua identificação depende de um classificador aplicado ao histórico das notas de empenho, e um classificador precisa ser aferido. Sorteou-se, para isso, uma amostra estratificada de 260 históricos distintos, julgados um a um.

**Tabela 7 — Amostra estratificada de validação do classificador do gasto com a política estadual de educação integral**

| Estrato | Descrição | Históricos no estrato | Sorteados | Confirmados como gasto do programa | Repasse ordinário | Não é gasto do programa | Duvidosos |
|---|---|---|---|---|---|---|---|
| P_alto | Classificados como programa, maior valor | 118 | 60 | 45 | 5 | 2 | 8 |
| P_med | Classificados como programa, valor médio | 472 | 50 | 4 | 42 | — | 4 |
| P_baixo | Classificados como programa, menor valor | 590 | 40 | 6 | 29 | 1 | 4 |
| N_susp | Não classificados, com termo correlato ao programa | 571 | 70 | 3 | 1 | 65 | 1 |
| N_resto | Demais não classificados | 42.794 | 40 | — | — | 40 | — |

Fonte: elaboração própria a partir dos registros de execução orçamentária da UG 160001 (SEDUC/RO).

Nota: a unidade amostral é o histórico distinto, e não a nota individual, porque a decisão de classificação depende apenas do texto e do projeto-atividade. Os estratos P aferem a precisão do classificador; os estratos N são necessários para o recall, já que um falso negativo só pode aparecer entre os registros não classificados.

O desenho da amostra merece registro. Ela não é aleatória simples sobre o conjunto dos empenhos, o que concentraria os sorteios nos registros irrelevantes e diria pouco sobre os casos difíceis. A estratificação por valor, no lado dos classificados, e a criação de um estrato de suspeitos, no lado dos não classificados, dirigem o esforço de julgamento para onde os erros efetivamente moram. O estrato N_susp é o que permite afirmar algo sobre o que o classificador possa ter deixado de fora: dos 70 registros sorteados entre os não classificados que continham termo correlato ao programa, 65 confirmaram-se corretamente excluídos.

Aplicados os pesos dos estratos, a precisão estimada é de 91,9%, com intervalo de confiança de 95% entre 86,9% e 96,0%, e o furo medido é de 3,9%. A distinção entre gasto próprio e repasse ordinário, que sustenta a Tabela 5, apresenta 96,3% de concordância por valor. São margens que não comprometem a leitura das ordens de grandeza aqui discutidas, e que ficam registradas para que o leitor as considere.

Quatro movimentos, portanto, convergem no mesmo biênio. A política é reorganizada pela Lei Complementar nº 1.214, de 21 de dezembro de 2023 (Rondônia, 2023a), que cria o Programa de Educação Integral e o estende aos Anos Finais do Ensino Fundamental. O incentivo federal que o sustentara em sua origem se retrai, e o Estado assume a maior parte do custeio, inclusive da gratificação de incentivo, nos termos dos artigos 19 a 22 da mesma lei. O gasto específico, em valores reais, cai 47,1% entre a promulgação da lei e o último exercício examinado. E o programa deixa de dispor de ação orçamentária própria, de modo que o Estado amplia formalmente a política ao mesmo tempo em que perde a capacidade de demonstrar, na peça orçamentária, quanto nela investe.

A coincidência temporal é o que confere força à leitura. Não se trata de uma retração difusa ao longo do recorte, mas de uma inflexão concentrada nos dois exercícios que sucedem imediatamente a lei de ampliação do programa. O momento em que a política ganha estatuto legal mais robusto e maior alcance formal é o mesmo em que perde recursos próprios, visibilidade orçamentária e financiamento federal.

Resta perguntar o que, dentro desse montante, pertence a cada um dos dois programas. A pergunta é legítima, já que a Tabela 4 mostrou que eles se repartem por etapa de ensino, e é justamente a ela que o dado publicado se recusa a responder. Os históricos das notas de empenho nomeiam um programa em apenas parte dos registros, e quando o fazem nomeiam quase sempre o mesmo. A Tabela 8 decompõe o gasto específico segundo o programa que cada nota menciona.

**Tabela 8 — Gasto específico com a educação integral em Rondônia segundo o programa nomeado na nota de empenho (2019–2025, em % do gasto específico do exercício)**

| Exercício | Escola do Novo Tempo | Educação Integral | Nenhum programa nomeado |
|---|---|---|---|
| 2019 | 94,3 | 0,0 | 4,6 |
| 2020 | 98,3 | 0,0 | 1,4 |
| 2021 | 96,6 | 0,0 | 3,3 |
| 2022 | 83,2 | 0,0 | 16,8 |
| 2023 | 65,4 | 0,7 | 33,9 |
| 2024 | 90,0 | 1,5 | 8,5 |
| 2025 | 86,1 | 0,9 | 12,8 |

Fonte: elaboração própria a partir dos registros de execução orçamentária da UG 160001 (SEDUC/RO); deflação pelo IPCA (IBGE), reais de dezembro de 2025.

Nota: as linhas não somam 100% porque uma mesma nota pode mencionar os dois programas. A coluna do Projeto Guaporé foi suprimida por responder por 1,1% em 2019, 0,3% em 2020 e nada nos exercícios seguintes.

A leitura da tabela é direta. Em todos os exercícios, o Programa Escola do Novo Tempo responde pela quase totalidade do gasto nomeado, e o Programa de Educação Integral não chega a 2% em nenhum deles, sequer depois de criado. O que a série mede, portanto, é predominantemente a despesa do programa de 2017, e não a do programa de 2023. A retração examinada acima é, em sua maior parte, retração do Ensino Médio em tempo integral.

O achado tem uma explicação precisa, e ela não é administrativa. A gratificação paga aos professores da rede, que concentra o gasto específico, continua sendo empenhada, mês a mês, sob a designação do programa de 2017, ainda na competência de outubro de 2025. A Lei Complementar nº 1.214, de 2023, criou no artigo 19 a Gratificação de Incentivo Educacional Integral, que não aparece em nenhum histórico de empenho da Secretaria em todo o período examinado. Não se trata de resíduo de nomenclatura: o programa de 2017 não foi extinto, sua lei não foi revogada, e é sob ele que segue remunerada a maior parte do corpo docente da rede de tempo integral.

Reencontra-se aqui, em outro registro, a advertência que percorre esta mediação. O dado orçamentário não permite separar o que a norma separa. A política que a lei de 2023 apresenta como reorganização aparece, na execução, como acréscimo de uma camada sobre um programa que continua a operar e a consumir os recursos. Essa distância entre a arquitetura legal e a materialidade da despesa é, ela própria, o dado, e seu sentido político será retomado na seção seguinte.

Convém delimitar o alcance dessa leitura. A predominância de um dos programas nos históricos mede o que as notas nomeiam, e não necessariamente o destino final de cada real empenhado, já que um terço do gasto de 2023 não nomeia programa algum. O que a decomposição estabelece com segurança é mais modesto e suficiente: não é possível, com o dado publicado, apurar separadamente o investimento no programa criado em 2023, e qualquer afirmação sobre o custo isolado dele careceria de base empírica.
A mediação econômica autoriza, quanto à educação integral, uma constatação simétrica à formulada a respeito da transferência de renda, e de sinal oposto. Enquanto a política federal de manutenção imediata da vida ampliou de forma real e substantiva os recursos destinados às famílias mais pobres do Estado, a política estadual de potencial formativo expandiu-se em norma e em número de escolas ao mesmo tempo em que contraía, em termos reais, o investimento que lhe é próprio. O confronto direto entre as duas grandezas, agora expressas na mesma moeda, é o objeto da seção seguinte.

### 6.2.3 O confronto entre as duas políticas: manutenção da vida e formação dos sujeitos

As subseções anteriores mediram cada política por si. Resta pô-las lado a lado, agora na mesma moeda, e isso exige duas precauções. A primeira é de natureza: as duas grandezas não pertencem ao mesmo ente nem ao mesmo tipo de despesa. A transferência de renda é despesa da União executada no território do Estado, decidida e financiada fora dele; o gasto específico com a educação integral é despesa da Secretaria de Estado da Educação, financiada em parte pela União e, cada vez mais, pelo tesouro estadual (Tabela 6). A segunda é de método: como se anunciou na introdução, o confronto não mede rendimento por unidade de despesa nem elege a política mais barata. O que ele pode mostrar é o movimento relativo das duas despesas, e é nesse movimento que se expressam as prioridades do Estado. A Tabela 9 reúne as duas séries das Tabelas 1 e 5.

**Tabela 9 — Transferência de renda federal e gasto específico com a educação integral em Rondônia, por exercício (2019–2025, em R$ de dezembro de 2025)**

| Exercício | Transferência de renda federal (R$ milhões) | Gasto específico com a educação integral (R$ milhões) | Razão entre as duas | Índice da transferência (2019 = 100) | Índice da educação integral (2019 = 100) |
|---|---|---|---|---|---|
| 2019 | 202,8 | 9,88 | 20,5 | 100 | 100 |
| 2020 | 58,6 | 11,58 | 5,1 | 29 | 117 |
| 2021 | 125,0 | 12,93 | 9,7 | 62 | 131 |
| 2022 | 607,6 | 13,98 | 43,5 | 300 | 141 |
| 2023 | 1.147,4 | 12,76 | 89,9 | 566 | 129 |
| 2024 | 1.144,4 | 10,79 | 106,1 | 564 | 109 |
| 2025 | 1.079,0 | 6,75 | 159,7 | 532 | 68 |

Fonte: elaboração própria a partir do painel VIS Data 3/SAGI-MDS e da base do Auxílio Brasil (Brasil, 2026b) e dos registros de execução orçamentária da UG 160001 (SEDUC/RO), Portal da Transparência do Estado de Rondônia (Rondônia, 2026a); deflação pelo IPCA (IBGE), reais de dezembro de 2025.

Nota: a razão divide o valor transferido pelo gasto específico do mesmo exercício. Em 2020 e 2021, a transferência está sob a lacuna do Auxílio Emergencial descrita em 6.2.1, e a razão desses anos subestima a distância real. Na leitura ampla da Tabela 5, que soma ao gasto específico o repasse ordinário às escolas, a razão de 2025 é de 61,8.

A ordem de grandeza é a primeira coisa que a tabela mostra. Em 2019, para cada real do gasto específico com a educação integral, a transferência de renda movia cerca de vinte no Estado; em 2025, cerca de cento e sessenta. No acumulado dos sete exercícios, a transferência somou R$ 4,36 bilhões e o gasto específico, R$ 78,7 milhões, razão de 55,5. Para dimensionar a escala, a transferência de 2025 equivale a cerca de um terço de tudo o que a Secretaria de Estado da Educação empenhou no mesmo ano.

A razão, contudo, não é o achado. Ela compara uma política que transfere renda a mais de cem mil famílias com o componente próprio de uma rede de vinte escolas, e seria sempre grande, qualquer que fosse a prioridade do Estado. O que lhe dá sentido é o fato de que ela cresce por dois movimentos de sinal contrário, que o Gráfico 8 põe no mesmo eixo.

**Gráfico 8 — Transferência de renda federal e gasto específico com a educação integral em Rondônia, em índice (2019–2025, 2019 = 100, valores reais)**

![Gráfico de linhas com dois índices de 2019 a 2025, base 2019 igual a 100. A transferência de renda federal cai a 29 e 62 em 2020 e 2021, na faixa da lacuna do Auxílio Emergencial, sobe a 300 em 2022 e a 566 em 2023, e fica em 564 e 532 em 2024 e 2025. O gasto específico com a educação integral sobe a 117, 131 e 141 entre 2020 e 2022, cai a 129 em 2023 e, depois da linha que marca a Lei Complementar nº 1.214, de dezembro de 2023, a 109 em 2024 e 68 em 2025](../Dados%20pesquisa/graficos_pei/confronto_bf_pei_indice.png)

Fonte: elaboração própria a partir da Tabela 9.

As duas trajetórias atravessam três momentos. Entre 2019 e 2021, a série da transferência está deprimida pela lacuna do Auxílio Emergencial e não admite leitura, enquanto o gasto específico com a educação integral cresce 31% em termos reais. Em 2022 e 2023, a transferência dá o salto examinado em 6.2.1, com a elevação do benefício por família, e chega a 5,7 vezes o valor de 2019; o gasto específico atinge o máximo da série em 2022 e começa a recuar. Entre 2023 e 2025, as duas despesas caem, mas em ritmos sem comparação: a transferência recua 6,0% em termos reais, e o gasto específico, 47,1%. Em 2025, a política de manutenção da vida movimenta mais de cinco vezes o que movimentava em 2019; a política de formação, dois terços.

O resultado se sustenta na leitura ampla. Somado o repasse ordinário às escolas, o investimento na educação integral recua 17,7% entre 2023 e 2025 e só fica acima do patamar de 2019 porque o repasse cresceu enquanto o gasto próprio encolhia (Tabela 5). O que se contrai, em qualquer das duas leituras, é o componente que só existe porque a política existe.

A retração tampouco se explica por uma redução do público atendido. A Tabela 10 divide o gasto específico pelas matrículas em tempo integral, nos Anos Finais do Ensino Fundamental e no Ensino Médio, das vinte escolas que compõem a rede em 2026, segundo os microdados do Censo Escolar (INEP, 2026a).

**Tabela 10 — Gasto específico com a educação integral por estudante em tempo integral nas escolas da rede estadual, por exercício (2019–2025, em R$ de dezembro de 2025)**

| Exercício | Escolas com matrícula em tempo integral | Matrículas em tempo integral | Das quais no Ensino Médio | Gasto específico por estudante | Gasto específico por estudante do Ensino Médio |
|---|---|---|---|---|---|
| 2019 | 16 | 4.961 | 3.458 | 1.991 | 2.857 |
| 2020 | 19 | 5.704 | 3.872 | 2.030 | 2.991 |
| 2021 | 19 | 6.315 | 4.345 | 2.047 | 2.975 |
| 2022 | 20 | 6.275 | 4.106 | 2.228 | 3.405 |
| 2023 | 20 | 6.321 | 4.175 | 2.019 | 3.056 |
| 2024 | 20 | 6.388 | 4.006 | 1.689 | 2.693 |
| 2025 | 20 | 5.929 | 3.548 | 1.139 | 1.904 |

Fonte: elaboração própria a partir dos microdados do Censo Escolar da Educação Básica de 2019 a 2025 (INEP, 2026a), da relação de escolas informada pela Gerência de Educação Integral da SEDUC/RO (Rondônia, 2026b) e dos registros de execução orçamentária da UG 160001 (SEDUC/RO); deflação pelo IPCA (IBGE), reais de dezembro de 2025.

Nota: matrículas em tempo integral nos Anos Finais e no Ensino Médio, na data de referência do Censo de cada ano. A rede é a de 2026, aplicada a todos os exercícios; escolas que ainda não ofertavam tempo integral entram com zero. A última coluna usa só o Ensino Médio, etapa do programa de 2017, que concentra o gasto nomeado (Tabela 8). O código INEP de uma das escolas na relação da Secretaria (11024969) não consta do Censo; usou-se o 11024968, da escola de mesmo nome em Alta Floresta D'Oeste.

Entre 2019 e 2023, o gasto específico por estudante em tempo integral manteve-se em torno de R$ 2 mil por ano, com máximo em 2022. Em 2025, caiu para R$ 1.139, recuo de 43,6% em relação a 2023, enquanto as matrículas recuaram 6,2%. Tomado só o Ensino Médio, o recuo é de 37,7%. A política não encolheu porque atende menos estudantes: atende quase o mesmo número com muito menos recurso próprio por estudante. A diferença entre a matrícula do Censo de 2025 (5.929) e os 5.407 estudantes informados pela Secretaria para 2026 (Tabela 4) decorre da data de referência e não altera a ordem de grandeza.

Lido à luz das mediações, o confronto diz algo sobre o Estado e algo sobre a relação entre as políticas. Sobre o Estado, mostra que a prioridade efetivamente assumida, tomado o Estado em sua totalidade federativa, recaiu sobre a reprodução imediata da vida e da força de trabalho, e não sobre a formação dos sujeitos. Essa prioridade, porém, não é decisão de um único ente. A expansão da transferência foi decidida pela União. A contração da educação integral ocorreu na esfera estadual e coincidiu com a retirada do financiamento federal: entre 2023 e 2025, os recursos do FNDE no gasto próprio caíram de R$ 8,02 milhões para R$ 2,14 milhões, e o tesouro estadual, que assumira parte do custeio desde 2022, não compensou a perda, ficando em R$ 4,61 milhões em 2025, abaixo dos R$ 4,74 milhões de 2023 (Tabela 6).

Sobre a relação entre as políticas, o confronto afasta uma leitura que a razão poderia sugerir. A educação integral não perdeu recursos para a transferência de renda: as duas despesas correm em orçamentos de entes distintos, e a expansão de uma não financiou a contração da outra. O dado confirma, no plano econômico, que as duas políticas não são alternativas concorrentes. A distância entre elas não resulta de uma escolha entre renda e escola, mas de duas decisões tomadas em esferas diferentes, que convergem no mesmo sentido: o Estado garante a sobrevivência e deixa a formação a cargo de um financiamento instável e decrescente.

Uma medida fica por fazer: a incorporação da folha da gratificação docente, solicitada à Superintendência Estadual de Gestão de Pessoas. Com ela será possível separar a Gratificação de Incentivo Educacional Integral da gratificação do programa de 2017 e verificar se parte da remuneração do corpo docente das escolas é empenhada em notas genéricas de folha, que o classificador não alcança. Se for, o gasto específico aumenta, e as Tabelas 9 e 10 serão refeitas. A ressalva pesa sobretudo sobre 2024 e 2025. A Gratificação de Incentivo Educacional Integral, criada no fim de 2023, não aparece em nenhum histórico de empenho (6.2.2), e parte da retração desses exercícios pode refletir pagamentos que passaram a correr em notas genéricas. Até que a folha o esclareça, a contração de 2024 e 2025 deve ser lida como contração do gasto que o Estado identifica como próprio da política, o que já é, por si, um dado sobre a visibilidade que ele lhe concede.

Encerra-se assim a mediação econômica. Ela estabelece o que o Estado fez com seus recursos, mas não por que o fez nem que concepção de sustentabilidade social essa escolha materializa. Essas perguntas cabem às mediações política e ideológica, examinadas a seguir.

## 6.3 A mediação política

Se a mediação econômica pergunta quanto o Estado destina, a mediação política pergunta como esse recurso é organizado e quem participa de sua gestão. Um mesmo volume orçamentário pode materializar desenhos de poder muito distintos, e é o exame dos arranjos institucionais que permite ler, para além do montante, as correlações de força inscritas em cada política. A pergunta orientadora, formulada na seção 6.1, é: que arranjos de poder se materializam em cada política, e quem participa de sua gestão?

### 6.3.1 O desenho institucional do Bolsa Família

O Bolsa Família é um programa federal de gestão descentralizada. Instituído pela Lei nº 10.836, de 2004 (Brasil, 2004), e recriado pela Lei nº 14.601, de 2023 (Brasil, 2023a), ele conjuga o financiamento pela União à execução pelos municípios, aos quais cabe cadastrar as famílias, ofertar os serviços de educação e saúde e monitorar o cumprimento das exigências do programa. Essa arquitetura federativa produz uma separação característica: quem financia não é quem executa. O ente que aporta os recursos, a União, transfere aos municípios a responsabilidade operacional, induzindo-os por mecanismos como o Índice de Gestão Descentralizada, que vincula repasses ao desempenho na gestão local do cadastro e das condicionalidades.

O instrumento que sustenta essa engrenagem é o Cadastro Único, regulamentado, no desenho atual, pelo Decreto nº 12.064, de 2024 (Brasil, 2024). Convém não tratá-lo como registro administrativo neutro. O Cadastro Único é a tecnologia política que define quem entra e quem permanece fora do programa: ao fixar a renda per capita como critério de elegibilidade, ele institui a focalização como opção de desenho, e não como imposição técnica. A escolha por focalizar na extrema pobreza, em vez de universalizar o benefício, é ela mesma uma decisão política, com consequências sobre quem o Estado reconhece como sujeito de proteção.

É nas condicionalidades que essa opção se explicita com maior nitidez. O programa exige das famílias beneficiárias contrapartidas nas áreas de educação e saúde, entre as quais a manutenção das crianças e adolescentes na escola, com frequência mínima, e o cumprimento da agenda de saúde, como o acompanhamento nutricional e a vacinação (Monnerat et al., 2007, p. 1459). A exigência não é operacionalmente inocente: transfere ao beneficiário a corresponsabilidade pela superação de sua própria pobreza e submete o recebimento do benefício a um controle permanente sobre a conduta das famílias.

A literatura crítica identifica nessa engrenagem uma tensão de fundo. Monnerat et al. (2007, p. 1460) formulam-na como o deslocamento do direito incondicional para a condicionalidade do direito, e sintetizam o dilema em uma pergunta que o desenho do programa não resolve: "a contrapartida é uma cobrança indevida, já que o direito é uma prerrogativa dos membros de uma sociedade? Ou é aceitável [...]?". A pergunta importa para esta análise porque revela que a condicionalidade não é um detalhe administrativo, mas o ponto em que o desenho do programa define a natureza mesma do benefício: se direito de cidadania ou se contrato sujeito a contrapartida vigiada.

A regulamentação vigente torna a tensão visível na sua própria linguagem. Em 2025, o Ministério do Desenvolvimento e Assistência Social, Família e Combate à Fome substituiu, na norma das condicionalidades, o termo "descumprimento" por "não cumprimento", "adotando uma linguagem que refuta a ideia punitivista", pois o primeiro poderia ser associado à "violação, desobediência ou desrespeito às regras, o que pode levar à criminalização das famílias" (Brasil, 2025a, p. 1-2). Pela mesma razão, a advertência deu lugar ao alerta, adotado "para enfatizar a corresponsabilidade das famílias" (Brasil, 2025a, p. 2). A escala de efeitos, porém, permaneceu: a família recebe alerta no primeiro registro de não cumprimento, tem o benefício bloqueado por um mês no segundo, suspenso por dois meses a partir do terceiro e, por fim, cancelado (Brasil, 2025b, p. 4), como mostra a Figura 2.

**Figura 2 — Efeitos do não cumprimento das condicionalidades do Programa Bolsa Família (Portaria MDS nº 1.058/2025, art. 15)**

![Recorte do art. 15 da Portaria MDS nº 1.058 de 2025. Destacados em amarelo os quatro efeitos aplicados de forma gradativa às famílias que não cumprem as condicionalidades: alerta no primeiro registro, bloqueio do benefício por um mês no segundo, suspensão por dois meses a partir do terceiro e cancelamento](../Dados%20pesquisa/figuras_documentos/fig_bf_portaria1058_efeitos.png)

Fonte: Brasil (2025b, p. 4). Destaques nossos.

O vocabulário abandona a punição; o mecanismo a conserva. A mudança não é apenas retórica, pois a norma determina que as famílias em não cumprimento sejam atendidas pelos serviços socioassistenciais do SUAS, como parte do trabalho social com famílias (Brasil, 2025b, p. 2). O que ela não altera é a natureza do benefício que Monnerat et al. (2007) chamam de condicionalidade do direito: o acesso à renda continua subordinado à verificação da conduta.

A instabilidade do próprio desenho, já registrada na mediação econômica como descontinuidade da série, adquire aqui seu sentido político. A sucessão que levou do Bolsa Família ao Auxílio Brasil, instituído pela Lei nº 14.284, de 2021 (Brasil, 2021b), e de volta ao Bolsa Família, recriado em 2023, não é acidente administrativo: é a expressão, no plano institucional, de uma disputa em torno do sentido da política de transferência de renda. Cada reformulação reescreveu regras de elegibilidade, valores e condicionalidades, de modo que a mesma população foi sucessivamente renomeada conforme a correlação de forças no comando do Estado federal. A disputa atingiu o próprio Cadastro Único. Com o Auxílio Emergencial e o autocadastramento por aplicativo, o cadastro deixou de ser o instrumento de seleção e teve a atualização interrompida, e "as pessoas identificadas pelo Estado como pobres e não pobres foram agrupadas no mesmo programa, em uma manobra eleitoral em que o Estado ampliou a cobertura até dezembro de 2022" (Gonçalves; Barreto; Martins, 2024, p. 118). O processo ajuda a compreender o salto do número de famílias cadastradas em Rondônia em 2022, registrado na seção 6.2.1, embora os dados reunidos não permitam medir quanto dele se deve a essa reorganização.

O momento em que essa disputa se torna mais visível é a elevação do benefício no interior do Auxílio Brasil. Como mostrou a mediação econômica, foi entre junho e agosto de 2022, e não com a recriação do Bolsa Família em 2023, que o valor médio real por família mais que triplicou em Rondônia, com a fixação de um piso de R$ 600 às vésperas do pleito. A coincidência entre o calendário eleitoral e o salto do benefício expõe o caráter político do desenho: valores e regras da transferência de renda não decorrem de um cálculo técnico de necessidade, mas das injunções da disputa pelo poder. A descontinuidade é, portanto, um dado político tanto quanto orçamentário.

Esses arranjos podem ser tipificados. Na tipologia de políticas públicas de Lowi (1972, p. 300), o Bolsa Família aproxima-se das políticas redistributivas, que operam no nível das classes sociais e deslocam recursos entre os que têm e os que não têm, categoria em que se situam medidas como o imposto de renda progressivo e a seguridade social. Tipificá-lo assim é responder, na formulação clássica de Lasswell (1984), à pergunta que define a política: "quem ganha o quê, quando e como". Mas o desenho formal não esgota a política efetivamente entregue. Como observam Lima e D'Ascenzi (2013, p. 104), "a discricionariedade dos implementadores é inevitável", pois os agentes locais detêm conhecimento das situações concretas e adaptam o plano a elas. No Bolsa Família, são os municípios que materializam as condicionalidades, e é na oferta desigual de escolas e serviços de saúde que a política desenhada se distancia da política vivida. Avaliar o programa apenas pela conformidade a seus objetivos formais, advertem os autores, leva a "desprezar os resultados reais da implementação" (Lima; D'Ascenzi, 2013, p. 106).

A mediação política revela, assim, um programa cujo arranjo combina financiamento centralizado e execução descentralizada, focalização como critério e condicionalidade como forma. Esses elementos não são neutros: eles configuram um modo específico de o Estado relacionar-se com a pobreza, que reconhece a família pobre como beneficiária mediante contrapartida, e não como titular incondicional de um direito. Resta saber que concepção de sustentabilidade social esse arranjo materializa, questão que só a mediação ideológica permite enfrentar.

### 6.3.2 O desenho institucional da Educação Integral

Se o arranjo do Bolsa Família é federal e opera por transferência monetária, o do Programa de Educação Integral é estadual e opera por oferta de serviço educacional. A comparação entre os dois desenhos não é entre coisas equivalentes, mas entre duas formas distintas de o Estado agir sobre a reprodução da vida. A caracterização do arranjo do PEI apoia-se nos marcos legais que o instituem e regulamentam, a Lei Complementar estadual nº 1.214, de 2023 (Rondônia, 2023a), e a Portaria SEDUC nº 1.861, de 2024 (Rondônia, 2024), articulados às análises de Musiau (2025) e Carvalho (2018), que examinaram sua implantação em Rondônia.

A trajetória do programa em Rondônia precede sua atual configuração. O ensino de tempo integral foi implantado no Estado em 2017, sob a denominação de Escola do Novo Tempo, criada pela Lei Complementar estadual nº 940, de 10 de abril de 2017, e restrita ao Ensino Médio. Como documenta Musiau (2025, p. 90), a adoção resultou de reunião realizada em 22 de novembro de 2016 entre a Secretaria de Estado da Educação, o Instituto de Corresponsabilidade pela Educação (ICE) e o Instituto Sonho Grande, na qual se decidiu adotar, a partir de 2017, um modelo de ensino integral concebido fora do aparelho estatal. Em 2023, a Lei Complementar nº 1.214, de 21 de dezembro, criou o Programa de Educação Integral, estendendo a jornada ampliada aos Anos Finais do Ensino Fundamental e revogando a Lei estadual nº 4.202, de 2017, que regia o Projeto Guaporé. O programa de 2017 não foi alcançado por essa revogação e segue vigente, de modo que a adesão ao modelo privado, feita antes de qualquer lei estadual de educação integral, permanece regendo o Ensino Médio da rede. A institucionalização legal veio depois da adesão a um modelo já pronto, e não a desfez.

Esse é o traço que distingue politicamente o PEI do Bolsa Família: sua matriz não é pública, mas resulta de uma parceria público-privada. O modelo adotado em Rondônia é o Modelo Escola da Escolha, cuja disseminação em larga escala, observa Musiau (2025, p. 58), deu-se justamente por meio da parceria público-privada firmada com o ICE. O Instituto, criado "por um grupo de empresários" (Musiau, 2025, p. 81), atua em rede com investidores como o Instituto Natura, o Instituto Sonho Grande, o Itaú BBA e grupos industriais (Musiau, 2025, p. 82). Diferentemente do Bolsa Família, cuja execução, embora descentralizada, permanece integralmente estatal, a educação integral rondoniense incorporou, em sua concepção pedagógica, na matriz curricular e na formação de professores, um modelo elaborado fora do aparelho estatal.

Convém, porém, delimitar o que a pesquisa documenta e o que não alcança. A presença do ente privado é atestada para a fase de implantação: além do registro da adesão em 2016, dois empenhos de 2020, no projeto-atividade do programa, custeiam passagens, hospedagem e espaços para a Formação Introdutória do Modelo Escola da Escolha, nomeando o modelo e o Programa Escola do Novo Tempo. Somam R$ 97,8 mil em valores nominais.

Depois de 2020, esse rastro desaparece. Nenhum empenho da Secretaria, até 2025, nomeia o modelo, o Instituto de Corresponsabilidade pela Educação ou qualquer outra organização congênere, e a resposta da Gerência de Educação Integral, de 2026, tampouco menciona parceiro privado. Não se pode afirmar, portanto, que uma organização privada opere hoje o programa.

O que se pode afirmar é outra coisa, e talvez mais significativa. O modelo deixou de precisar de seu formulador. Seus componentes foram transpostos para a norma estadual, e é a Portaria SEDUC nº 1.861/2024 que hoje os prescreve, executados por servidores públicos e custeados pelo tesouro estadual. A racionalidade de origem privada internalizou-se no aparelho de Estado, que a reproduz por conta própria.
Essa participação não é externa à norma: a própria Lei Complementar nº 1.214/2023, em seu artigo 28, autoriza a administração a valer-se da contribuição de organizações da sociedade civil, mediante parceria específica, com ou sem transferência de recursos financeiros. O fundamento legal da relação público-privada está, portanto, inscrito na lei que institucionaliza o programa, ainda que esta não nomeie o Instituto.

Essa participação não é neutra do ponto de vista da formação. A matriz curricular do programa combina a Base Nacional Comum Curricular a uma base diversificada composta por componentes como Eletivas, Estudo Orientado e Projeto de Vida (Musiau, 2025, p. 100), sendo este último apresentado como o "coração" do modelo (Musiau, 2025, p. 89). O eixo formativo, centrado na construção do projeto de vida e no protagonismo do estudante, expressa uma concepção determinada de sujeito, que Musiau (2025, p. 53) associa à racionalidade neoliberal e à mercantilização do sistema educacional. Esses componentes não pertencem apenas à fase estudada por Musiau: a Portaria SEDUC nº 1.861, de 2024, que regulamenta o PEI vigente, define entre seus eixos o Projeto de Vida, o Protagonismo, o Estudo Orientado, as Eletivas e os Guias de Aprendizagem, elementos-assinatura do mesmo modelo, o que confirma sua continuidade no programa atual. Quem concebe o currículo concebe a formação, e no PEI essa concepção foi, em parte, delegada a uma organização privada.

No plano da governança, o arranjo opera por adesão das escolas e por incentivo seletivo ao corpo docente. A Lei Complementar nº 1.214/2023 exige do professor do PEI dedicação de quarenta horas semanais a uma única unidade escolar, distribuídas nos dois turnos (art. 9º), e institui a Gratificação de Incentivo Educacional Integral (GIEI), custeada pelo Estado e não incorporável aos vencimentos (arts. 19 a 22). Para o professor em regência, a GIEI é de R$ 900,00 mensais; para as funções de coordenação, alcança R$ 3.500,00. Trata-se de incentivo condicionado à atuação no programa, e não de parcela permanente da carreira. Carvalho (2018, p. 133) já identificara, entre os docentes das escolas de tempo integral em Rondônia, essa gratificação por dedicação como um dos fatores de motivação para o ingresso e a permanência no modelo. Uma mudança marca a distância entre o arranjo de 2017 e o atual, e ela é de fonte, não de programa: enquanto as gratificações da rede eram custeadas com recursos federais, passaram a ser financiadas com recursos do próprio Estado, que assumiu o custo da política.

A mesma norma regula o trabalho docente pelos critérios do modelo. O desempenho do professor é aferido segundo o "Modelo de Gestão utilizado nas escolas do Programa de Educação Integral, denominado Tecnologia de Gestão Educacional - TGE" (Rondônia, 2024, p. 13). A TGE é a tecnologia de gestão do Modelo Escola da Escolha, desenvolvida em 2004 no Ginásio Pernambucano e inspirada, segundo o próprio Instituto, na "mensagem educativa de Norberto Odebrecht" (ICE, 2016 apud Musiau, 2025, p. 126). A Portaria prevê, ainda, a exclusão do servidor por "não adaptação ao modelo do programa" (Rondônia, 2024, p. 14). A permanência no programa, e com ela a gratificação, depende, portanto, da adesão ao modelo, e não apenas do exercício da docência.

A literatura sobre outra organização privada com atuação nas redes públicas ajuda a dimensionar esse mecanismo. Na revisão de 64 trabalhos sobre o Instituto Ayrton Senna, Silva e Jacomini (2018, p. 935) registram que o estabelecimento de metas e resultados a cumprir "independentemente das condições para sua realização" intensificou o trabalho docente e que a separação entre quem planeja e quem executa tornou esse trabalho "alienado". Os casos não são idênticos, pois o instituto é outro e esta pesquisa não ouviu os professores do programa rondoniense. O desenho normativo do PEI, contudo, contém os mesmos dispositivos: metas, avaliação pela conformidade ao modelo e permanência condicionada.

O desenho normativo descrito até aqui não antecedeu o programa; veio depois dele. O governo estadual informa ter implantado o Programa de Educação Integral em 2023, em nove escolas de sete municípios (Rondônia, 2023e), e a lei que o institui só seria sancionada em 21 de dezembro daquele ano. Em reuniões promovidas pelo sindicato da categoria entre 14 e 21 de junho de 2023, os professores relataram que a transição para o programa "ocorreu de maneira abrupta, sem legislação normativa e unificadora" (SINTERO, 2024). A política foi primeiro executada e depois legislada, o que já indica onde se tomaram as decisões que a definem.

A tramitação da lei confirma a indicação. A mensagem do governador que encaminhou o projeto é datada de 12 de dezembro de 2023, foi assinada na manhã do dia 13 e pedia a "pronta aprovação" da matéria (Rondônia, 2023b, p. 2). No mesmo dia, a partir das 12h17, a Assembleia Legislativa reuniu-se em sessão extraordinária, por sistema de deliberação remota, e aprovou o projeto em votação única e nominal, ao lado de uma série de outros projetos do Executivo, por 20 votos favoráveis e nenhum contrário (Rondônia, 2023c, f. 1, 8). O parecer, dado em plenário pelas comissões, limitou-se a declarar o projeto "dentro das técnicas legislativas, dentro das normas constitucionais", e a presidência, ao pôr o parecer em discussão, registrou: "Não havendo quem queira discutir" (Rondônia, 2023d).

O registro não autoriza afirmar que não tenha havido negociação, que pode ter ocorrido fora dos documentos públicos. Autoriza afirmar que o modelo pedagógico, a jornada de quarenta horas e a gratificação condicionada não foram objeto de debate na arena legislativa. O conteúdo da política foi definido no Executivo, sobre um modelo cuja origem privada se documentou acima, e o Legislativo o ratificou. É o que a tipologia de Lowi faz esperar de uma arena distributiva, organizada pela troca de apoios e não pelo conflito que marca a redistributiva (Quadro 3). É também a forma institucional do consenso passivo discutido na seção 6.4.2: o consenso não se construiu no debate, foi codificado em norma.

Onde há conflito registrado, ele recai sobre outro objeto. Em agosto de 2023, a única proposição parlamentar sobre o tema indicava ao Executivo a criação de uma gratificação de dedicação exclusiva para os professores de quarenta horas das escolas de tempo integral (Crispin, 2023). O Sindicato dos Trabalhadores em Educação no Estado de Rondônia levou ao Ministério Público estadual as dificuldades listadas pelos profissionais: falta de formação para o modelo, insuficiência de materiais, problemas de conectividade, sobrecarga de trabalho e deficiências estruturais das escolas. Na reunião de janeiro de 2024, a Secretaria apresentou a aprovação da Lei Complementar nº 1.214/2023 como providência cumprida. Quanto à gratificação, ainda não paga, a presidente do sindicato relatou ter ouvido da Secretaria que "ainda está sendo trabalhado essa situação e que a responsabilidade é do RH" (SINTERO, 2024).

As forças organizadas disputam, assim, as condições e a remuneração do trabalho docente, e não o desenho da formação. Para o professor, a política aparece como jornada, gratificação e estrutura; o currículo, o Projeto de Vida e a gestão por resultados chegam prontos, definidos fora da arena em que ele se organiza. A assimetria completa o que se disse sobre a coerção, imediata sobre o professor (Quadro 3): ela encontra resistência no terreno das condições de trabalho, e não no terreno em que se decide que sujeito a escola deve formar. As fontes, cabe registrar, são documentos oficiais e uma matéria do próprio sindicato, e não esgotam as posições dos atores.

Esses arranjos podem ser tipificados por contraste com o Bolsa Família. Se este se aproxima das políticas redistributivas na tipologia de Lowi (1972, p. 300), o PEI aproxima-se antes das políticas distributivas e regulatórias: não desloca renda entre classes, mas organiza a oferta de um serviço a um público selecionado por adesão, regulando currículo, jornada e trabalho docente. Também aqui o desenho formal não esgota a política entregue. Num modelo de adesão, a discricionariedade dos implementadores, que Lima e D'Ascenzi (2013, p. 104) consideram inevitável, incide sobre quais escolas aderem, com que estrutura e com que corpo docente, de modo que a educação integral efetivamente ofertada varia conforme as condições desiguais de cada município e de cada unidade.

O Quadro 3 sistematiza esse contraste. Lowi parte do pressuposto de que as políticas determinam a política e de que o fato político mais significativo do governo é a coerção. Os tipos de política distinguem-se, então, pela probabilidade da coerção, remota ou imediata, e pelo ponto em que ela se aplica, a conduta individual ou o ambiente da conduta (Lowi, 1972, p. 299). Daí os quatro formatos, distributivo, regulatório, redistributivo e constitutivo, cada qual com formas próprias de apoio e de rejeição e com disputas que passam por arenas diferenciadas (Souza, 2006, p. 28).

**Quadro 3 — O Bolsa Família e a educação integral estadual na tipologia de políticas públicas de Lowi**

| Critério da tipologia | Bolsa Família | Educação integral estadual (Escola do Novo Tempo e PEI) |
|---|---|---|
| Probabilidade da coerção | Dupla: remota no financiamento, deslocado para a receita geral da União; imediata sobre a família, pelas condicionalidades de educação e saúde que condicionam a manutenção do benefício | Remota para o estudante, que recebe um serviço; imediata para o professor, sujeito à dedicação de quarenta horas a uma única escola e à exclusão por não adaptação ao modelo |
| Ponto de aplicação da coerção | Ambiente da conduta: a seleção opera por categoria de pessoa, a renda per capita registrada no Cadastro Único | Conduta individual: adesão escola a escola e regulação do trabalho de cada docente |
| Tipo predominante | Redistributivo, com traço regulatório nas condicionalidades | Distributivo na oferta seletiva às escolas aderentes; regulatório no currículo, na jornada e no trabalho docente |
| Exemplos que Lowi associa ao tipo | Imposto de renda progressivo, seguridade social e controle do crédito | Subsídios, tarifas e política de terras (distributivo); proibição de fraude e de concorrência desleal (regulatório) |
| Arena política associada ao tipo | Centralizada, no nível do sistema, com conflito ideológico e de status, isto é, por tipo de pessoa | Descentralizada e local, organizada por identidade e troca de apoios (distributivo); barganha com grupos de interesse (regulatório) |
| Como a arena se manifesta em Rondônia, de 2019 a 2025 | Decisões concentradas na União; sucessão entre Bolsa Família, Auxílio Brasil e Bolsa Família recriado; piso de R$ 600 fixado em 2022, ano eleitoral (6.2.1 e 6.3.1) | Adesão decidida em 2016 pela SEDUC com o ICE e o Instituto Sonho Grande, antes de qualquer lei estadual; PEI implantado em 2023 e legislado depois, com aprovação no dia em que o projeto chegou à Assembleia, sem debate, por 20 votos a 0; conflito sindical sobre condições de trabalho e gratificação, não sobre o modelo; 20 escolas em 13 municípios; gratificação e permanência docente condicionadas ao modelo (6.2.2 e 6.3.2) |
| O que a tipologia não alcança | O conteúdo de classe da redistribuição: a renda é transferida sem alterar as relações que produzem a pobreza | O conteúdo da formação: quem concebe o currículo e que sujeito ele pretende formar |

Fonte: elaboração própria a partir de Lowi (1972, p. 299-300) e Souza (2006, p. 28), com os dados das seções 6.2 e 6.3.

Nota: a classificação indica o tipo predominante. Nenhuma das duas políticas se confunde com o tipo constitutivo, que lida com procedimentos (Souza, 2006, p. 28) e que Lowi (1972, p. 300) ilustra com a redivisão eleitoral e a criação de órgãos.

A tipologia provém da ciência política norte-americana e não se filia a nenhum dos três polos que organizam esta pesquisa. É usada aqui como instrumento descritivo da mediação política, e não como chave explicativa. Ela mostra que as duas políticas mobilizam formas distintas de coerção e se decidem em arenas distintas: uma, centralizada e ideologicamente disputada no plano federal; outra, negociada no executivo estadual com organizações privadas e implantada escola a escola.

O que ela não mostra está na última linha do quadro. O caráter redistributivo do Bolsa Família não informa que a redistribuição se detém na renda, e o caráter distributivo e regulatório da educação integral não informa que a regulação do currículo foi concebida por aparelhos privados de hegemonia. Esses conteúdos pertencem à mediação ideológica, examinada a seguir.

A mediação política revela, assim, dois arranjos de natureza distinta. O Bolsa Família é uma política pública de transferência de renda, de execução estatal e alcance redistributivo, ainda que condicionada. O Programa de Educação Integral é uma política de oferta educacional que, em seu desenho rondoniense, incorpora um ente privado na definição do que e de como se ensina, e opera por adesão seletiva de escolas e docentes. Resta saber que concepção de sustentabilidade social cada um desses arranjos materializa, questão que só a mediação ideológica permite enfrentar.

## 6.4 A mediação ideológica

As mediações econômica e política descreveram quanto o Estado destina a cada política e como cada uma se organiza. Resta a pergunta que as atravessa: que concepção de sustentabilidade social cada política materializa em seu desenho, e o que isso revela sobre o projeto de sociedade subjacente à ação estatal? A resposta mobiliza a tipologia construída no capítulo teórico, segundo a qual ao menos três concepções disputam o sentido da sustentabilidade social: a neoliberal, centrada na formação de capital humano e na responsabilização individual; a do Estado de bem-estar, centrada nos direitos universais e na desmercadorização; e a contra-hegemônica, centrada na reprodução social plena e na emancipação dos sujeitos. Classificar cada política nesses polos não é rotulá-la, mas explicitar o projeto de sociedade que seu desenho põe em movimento.

### 6.4.1 O Bolsa Família entre a focalização neoliberal e o piso redistributivo

O desenho do Bolsa Família, examinado na mediação política, opera na gramática neoliberal. A focalização na extrema pobreza, a seleção pela renda per capita e, sobretudo, a condicionalidade que exige contrapartidas em educação e saúde inscrevem o programa em uma concepção que responsabiliza o beneficiário pela superação de sua própria condição. Nesse registro, a transferência não é reconhecida como direito incondicional de cidadania, mas concedida mediante conduta vigiada, o que aproxima o programa do polo em que a proteção social se subordina à lógica da corresponsabilização individual.

Essa gramática não é atribuída ao programa de fora: está nos documentos com que o próprio Estado o justificou. A Exposição de Motivos que acompanhou a criação do Bolsa Família, em 2003, apresentava as condicionalidades como mecanismos que "introduzem a possibilidade de emancipação sustentada de seus beneficiários" e afirmava que "condicionar esse recebimento ao efetivo 'investimento' das famílias em suas capacidades é vital para garantir que o processo de inclusão social seja sustentável" (Brasil, 2003). O mesmo texto reconhecia que a pobreza é "um fenômeno complexo e multidimensional, não sendo possível combatê-la de forma duradoura apenas com transferências de renda" (Brasil, 2003). A Figura 3 reproduz o trecho do "investimento".

**Figura 3 — Justificativa das condicionalidades na Exposição de Motivos da criação do Programa Bolsa Família (2003)**

![Recorte da Exposição de Motivos nº 47 da Casa Civil, de 2003. Destacado em amarelo o trecho segundo o qual condicionar o recebimento ao efetivo investimento das famílias em suas capacidades é vital para garantir que o processo de inclusão social seja sustentável](../Dados%20pesquisa/figuras_documentos/fig_bf_em2003_investimento.png)

Fonte: Brasil (2003). Destaques nossos.

Vinte anos depois, a Exposição de Motivos que recriou o programa repete a fórmula em termos ainda mais explícitos. As condicionalidades são mantidas como eixo estruturante pela "sua importância central para a ruptura do ciclo intergeracional de reprodução da pobreza", e promover o acesso à saúde e à educação "é fundamental para o desenvolvimento de capital humano, em particular, entre as crianças e adolescentes" (Brasil, 2023b, p. 4). A justificativa econômica acompanha a formativa: a recriação era necessária, entre outros aspectos, para "melhorar o custo-efetividade do gasto com a política pública em questão" (Brasil, 2023b, p. 2), e a focalização na primeira infância é defendida pela sua importância para "a plena formação do cidadão" (Brasil, 2023b, p. 3). A Figura 4 reproduz o trecho central.

**Figura 4 — Condicionalidades e capital humano na Exposição de Motivos da recriação do Programa Bolsa Família (2023)**

![Recorte da Exposição de Motivos Interministerial nº 6 de 2023. Destacados em amarelo os trechos sobre a importância central das condicionalidades para a ruptura do ciclo intergeracional de reprodução da pobreza e sobre o acesso à saúde e à educação como fundamental para o desenvolvimento de capital humano](../Dados%20pesquisa/figuras_documentos/fig_bf_emi2023_capital_humano.png)

Fonte: Brasil (2023b, p. 4). Destaques nossos.

O vocabulário do capital humano é o mesmo que a seção 6.4.2 encontra nos documentos da educação integral, e a crítica de Frigotto (2010, p. 82) alcança os dois: proteção e formação passam a ser lidas como investimento individual, cujo retorno se mede pela saída da pobreza. A Exposição de 2023 traz, contudo, um contraponto que impede reduzir o programa a essa gramática. Ela se abre com o dispositivo constitucional segundo o qual "todo brasileiro em situação de vulnerabilidade social terá direito a uma renda básica familiar, garantida pelo poder público em programa permanente de transferência de renda" e conclui que a transferência aos mais pobres "é um imperativo da ordem jurídica brasileira" (Brasil, 2023b, p. 1). O documento combina, portanto, duas linguagens: a do direito à renda, inscrita na Constituição, e a do investimento em capital humano, que condiciona esse direito à conduta.

Seria apressado, contudo, encerrar aí a classificação. A mediação econômica revelou que a expansão real do benefício, que elevou o valor médio por família de R$ 218, em 2019, para R$ 733, em 2024, tem alcance materialmente redistributivo, no sentido estrito de que recursos custeados por tributação geral são deslocados para as famílias mais pobres do Estado, ampliando suas condições imediatas de vida. Esse efeito aproxima o programa, em sua substância, de um elemento próprio do polo do bem-estar, ainda que sem a universalidade que o caracteriza.

O critério de Harvey, apresentado na seção 2.2, permite dizer onde está a ambiguidade. Pela forma, o programa coincide com o Estado neoliberal que o autor descreve: a proteção é condicionada a contrapartidas individuais, e a saída da pobreza passa a depender do investimento das famílias em seu capital humano, segundo a lógica que reduz a rede de proteção "em favor de um sistema que acentua a responsabilidade individual" (Harvey, 2008, p. 86; ver também p. 76). Pelo efeito material observado de 2019 a 2025, porém, o Bolsa Família vai em direção oposta ao mecanismo que Harvey (2008, p. 176) toma como central no Estado neoliberalizado, o de redistribuir para cima por meio de "cortes de gastos públicos que sustentam o salário social": em Rondônia, o valor real transferido às famílias pobres cresceu. O próprio autor adverte que, no Estado neoliberal real, "tornam-se rapidamente evidentes desvios do modelo da teoria neoliberal" (Harvey, 2008, p. 80). Classificar o programa exige, portanto, separar a gramática que o organiza do sentido material do gasto que ele mobiliza.

A gramática tem genealogia conhecida. Na abordagem neoliberal, os programas de proteção destinados "aos excluídos do mercado e aos pobres" são vistos como fatores que tolhem a livre iniciativa, porque se julga "que induzem os beneficiários à acomodação e à dependência dos subsídios estatais" (Azevedo, 2004, p. 13). As condicionalidades respondem a essa suspeita: a transferência é concedida, mas sob a vigilância de contrapartidas que provem o esforço da família. O ganho material, por sua vez, não está fora da dominação que essa gramática expressa. Poulantzas, retomado por Azevedo, adverte que a garantia, pelo Estado capitalista, de interesses econômicos de certas classes dominadas "não pode ser concebida, apressadamente, como limitação do poder político das classes dominantes": é sempre possível traçar "uma *linha de demarcação*, abaixo da qual essa garantia de interesses econômicos de classes dominadas por parte do Estado capitalista não só não põe diretamente em questão a relação política de dominação de classe, mas constitui mesmo um elemento dessa relação" (Poulantzas, 1977 apud Azevedo, 2004, p. 46). A ambiguidade do Bolsa Família tem aí o seu limite: o efeito redistributivo é real e amplia as condições imediatas de vida, mas se mantém aquém dessa linha.

A cautela tem também fundamento histórico, pois nem toda proteção focalizada é, por definição, neoliberal. Em sua história da questão social, Castel mostra que os reformadores do século XIX conceberam o social como um conjunto de práticas para atenuar o déficit material e moral das classes inferiores, intervenção cujo sentido ele resume assim: "trata-se de amenizar a miséria, não de repensar, a partir dela, as condições da existência de um poder" (Castel, 1998 apud Ferreira, 2007, p. 144). Foi a sociedade salarial do século XX que deslocou a proteção para o campo do direito, e a crise contemporânea é a do enfraquecimento dessa condição salarial e das proteções a ela vinculadas (Ferreira, 2007, p. 142-144). Castel não escreve a partir do materialismo histórico-dialético, e sua reconstrução, centrada na sociedade salarial e nas proteções a ela vinculadas, situa-se no horizonte do polo do Estado de bem-estar. É mobilizado aqui como reconstrução histórica da proteção social, e não como chave interpretativa.

O Bolsa Família situa-se nesse terreno ambíguo. Guarda da assistência clássica a finalidade de amenizar a miséria sem tocar as condições que a produzem, mas o faz sob a forma de programa instituído em lei e financiado por tributação geral, que a crise da sociedade salarial tornou permanente. Classificá-lo apenas como neoliberal apagaria essa história. Gonçalves, Barreto e Martins (2024, p. 121) chegam a conclusão semelhante a partir do Serviço Social: os programas de transferência de renda "possibilitam o acesso à renda para um grande número de famílias que vivem em situação de pobreza, mas não são capazes de ir além da contenção e controle desta nem de se orientar por uma visão de totalidade"; ainda assim, pela via do acesso à saúde e à educação, é possível situar o programa "na contratendência ao assistencialismo".

Os conceitos de Castel apresentados na seção 2.2 permitem precisar essa ambiguidade. O Bolsa Família não é propriedade social em sentido estrito: não decorre da filiação ao trabalho, depende da renda declarada ao Cadastro Único e do cumprimento de contrapartidas, e não se incorpora à pessoa como a aposentadoria. Aproxima-se antes do "pacote mínimo de direitos direcionado aos pobres" com que Nardi (2003, p. 45) descreve o destino da universalização prometida em 1988. Castel, por sua vez, criticava a proposta de uma renda de cidadania dissociada do trabalho por tender a criar uma "cidadania de segunda classe", uma "pseudo-integração pela dependência" (Nardi, 2003, p. 52). A advertência converge com a leitura de Trovão e Dedecca (2025), retomada na seção 4.1.3, sobre a relativa dependência das populações atendidas em relação à política. Fabrício Maciel (2019, p. 102) registra a mesma dificuldade na obra de Castel: "há uma margem estreita entre as medidas específicas que visam a ajudar públicos em dificuldade e sua instalação em sistemas de categorização que lhes atribuem um status de cidadãos de segunda classe".

O modelo de zonas de Castel ajuda a situar o programa no caso brasileiro. Entre a integração e a desfiliação, Castel descreve uma "zona da assistência", em que é a esfera pública que impede o desligamento de quem foi atingido pela precarização; na França, essa zona é garantida pela renda mínima de inserção. Escrevendo no início dos anos 2000, Brandão (2002, p. 148, 155-156) observava que essa zona parecia "muito distante de nossa realidade", na qual predominava a vulnerabilidade. Lido nessa chave, o Bolsa Família é a construção tardia e focalizada de uma zona da assistência num país que não conheceu a sociedade salarial. Seu limite é o mesmo da zona que ele institui: segura o vínculo mínimo de quem está fora do trabalho protegido sem alterar as relações que o mantêm fora.

Castel percebeu ainda, no caso francês, um paradoxo que ilumina as condicionalidades. O sistema de ajuda social contemporâneo "apenas reforma e legitima a meritocracia", pois exige de quem está fora do mercado a mesma disposição e disciplina de que precisaria para ser empregado: o amparo cobra do desfiliado "a mesma capacidade meritocrática que o integraria ao mercado, se ele a tivesse" (Maciel, 2014, p. 122). A contrapartida exigida das famílias do Bolsa Família não é idêntica ao caso francês, mas obedece à mesma lógica, que faz da proteção um prêmio pela conduta. A lógica ganhou forma explícita no Auxílio Brasil, que, segundo Gonçalves, Barreto e Martins (2024, p. 118), "retoma a agenda de moralização das expressões da pobreza ao estimular o discurso da autorresponsabilização das pessoas pela sua situação de pobreza" e aposta no esforço individual como via de saída.

O programa materializa, portanto, uma concepção contraditória de sustentabilidade social: neoliberal em sua forma, focalizada e condicionada, mas redistributiva em seu efeito material. O que ele não realiza é o polo contra-hegemônico. A transferência de renda atua sobre a privação imediata, garantindo a manutenção da vida, mas não sobre as determinações estruturais que reproduzem a pobreza, nem sobre as condições de formação e autonomia dos sujeitos. É, na formulação adotada por esta pesquisa, uma sustentabilidade de sobrevivência, e não de emancipação, o que sustenta, no plano ideológico, a parte da hipótese referente à transferência de renda.

### 6.4.2 A educação integral: a ideia emancipatória e sua captura neoliberal

Com a educação integral, a mediação ideológica encontra sua tensão mais aguda, e ela exige distinguir dois planos que não coincidem: a educação integral como ideia e o Programa de Educação Integral como ele se materializou em Rondônia.

Como ideia, a educação integral filia-se ao polo contra-hegemônico. A tradição que a formulou, discutida no capítulo sobre as duas políticas, concebe a ampliação da jornada e da formação não como preparação para o mercado, mas como formação humana em sentido pleno, orientada à autonomia e à emancipação do sujeito, na direção da escola unitária de inspiração gramsciana. É nessa acepção, e apenas como possibilidade, que a hipótese desta pesquisa associa a educação integral à sustentabilidade social efetiva, por atuar sobre as condições de formação.

O Programa de Educação Integral efetivamente implantado em Rondônia, todavia, não coincide com essa ideia. Como mostrou a mediação política, sua arquitetura formativa provém do Modelo Escola da Escolha, concebido por uma organização privada e hoje incorporado à norma estadual. A oferta continua pública; o que se partilha com o setor privado é a concepção e o acompanhamento da gestão, forma que Azevedo (2004, p. 15) identifica como própria da abordagem neoliberal da educação básica. O eixo dessa arquitetura, centrado no Projeto de Vida e no protagonismo do estudante, que a Portaria SEDUC nº 1.861/2024 mantém como estruturante, expressa, na leitura de Musiau (2025, p. 53), uma racionalidade neoliberal. O protagonismo aqui mobilizado não é o da formação crítica para a autonomia, mas o do sujeito responsabilizado por gerir a si mesmo como capital, na exata concepção que a teoria do capital humano, criticada por Frigotto (2010, p. 82), converte a educação em investimento individual e ajuste funcional ao mercado. A forma institucional que a educação integral assumiu em Rondônia aproxima-se, assim, do polo neoliberal, o mesmo que preside o desenho do Bolsa Família.

A Portaria SEDUC nº 1.861/2024 permite dar a essa leitura materialidade documental, pois é nela que a concepção de sujeito do programa se inscreve como norma. O art. 3º define o Projeto de Vida como "documento elaborado pelo estudante, que expressa metas e define prazos por meio de um plano de ação, com vistas à realização das suas perspectivas em relação ao futuro", e o Protagonismo como a condição de estudantes que vão "assumindo gradualmente a responsabilidade de seus conhecimentos, aprendizagem e da criação do seu Projeto de Vida" (Rondônia, 2024, p. 3).

A gramática é a mesma que a norma reserva à gestão da escola. No mesmo artigo, o Plano de Ação é definido como "tecnologia de gestão escolar de natureza estratégica", que "envolve diagnóstico, definição de premissas, objetivos, indicadores e metas a serem alcançadas" (Rondônia, 2024, p. 3). Metas, prazos e plano de ação governam a unidade escolar e, pela mesma Portaria, a vida do estudante. A racionalidade gerencial que preside a escola é transposta para a formação do sujeito. A Figura 5 reproduz os incisos do art. 3º em que essa transposição se lê na própria letra da norma.

**Figura 5 — Definições de Plano de Ação, Projeto de Vida e Protagonismo na Portaria SEDUC nº 1.861/2024 (art. 3º, incisos VI a XII)**

![Recorte do art. 3º da Portaria SEDUC nº 1.861 de 2024, com os incisos VI a XII. Destacados em amarelo: o inciso VI, que define o Plano de Ação como tecnologia de gestão escolar de natureza estratégica, com diagnóstico, objetivos, indicadores e metas; e os incisos IX e X, que definem o Projeto de Vida como documento que expressa metas e define prazos por meio de um plano de ação e o Protagonismo como processo em que os estudantes assumem gradualmente a responsabilidade de seus conhecimentos, aprendizagem e da criação do seu Projeto de Vida](../Dados%20pesquisa/figuras_documentos/fig_portaria1861_art3.png)

Fonte: Rondônia (2024, p. 3). Destaques nossos.

O peso desse eixo na matriz curricular mostra que não se trata de componente acessório. No Ensino Médio, o Projeto de Vida ocupa duas aulas semanais em cada uma das três séries, 240 aulas no total, o dobro das 120 atribuídas a Filosofia, a Sociologia ou a História. Somam-se a ele a Tutoria, com outras 240 aulas, os Clubes de Protagonismo, com 84 horas, e o Pós-Médio, com 40 aulas (Rondônia, 2024, p. 17). A distribuição do tempo escolar é, ela mesma, uma decisão sobre o que formar.

Também a forma de avaliar o componente diz o que se espera do estudante. O art. 26 prescreve que o Projeto de Vida seja avaliado pela "verificação sistemática dos comportamentos observáveis do estudante, quanto ao investimento na construção do plano de ação de seu projeto de vida cotidianamente", e enumera as habilidades a observar: "autoconhecimento, autonomia, autorregulação, compromisso, iniciativa, planejamento, resolutividade, responsabilidade pessoal e social" (Rondônia, 2024, p. 12). O que se afere não é a apropriação de um conhecimento, mas a conformidade de uma conduta, e o vocabulário do "investimento" na própria trajetória ecoa a teoria do capital humano criticada por Frigotto (2010, p. 82). Ao final do semestre, o professor elabora "um parecer descritivo, versando sobre atitudes e ações dos estudantes que forem observadas" (Rondônia, 2024, p. 12). A Figura 6 mostra o dispositivo.

**Figura 6 — Critérios de avaliação do Projeto de Vida e da Avaliação Semanal na Portaria SEDUC nº 1.861/2024**

![Recorte da Portaria SEDUC nº 1.861 de 2024 com os critérios de avaliação do Projeto de Vida, do Pós-Médio e da Avaliação Semanal. Destacados em amarelo: a avaliação do Projeto de Vida pela verificação sistemática dos comportamentos observáveis do estudante quanto ao investimento na construção do plano de ação, com a lista de habilidades a observar; e a regra de que o simulado é uma das avaliações semanais](../Dados%20pesquisa/figuras_documentos/fig_portaria1861_art26.png)

Fonte: Rondônia (2024, p. 12). Destaques nossos.

A norma carrega, além disso, o léxico de seu formulador. A Portaria atribui ao coordenador os "três centros de resultado", a cumprir "levando em consideração os 4 (quatro) pilares da educação, a prática educativa da pedagogia da presença e a educação interdimensional" (Rondônia, 2024, p. 5), e define os Clubes de Protagonismo como espaço de "formação do jovem autônomo, solidário e competente" (Rondônia, 2024, p. 3).

Essas categorias não nasceram na Secretaria. Os quatro pilares da educação, a pedagogia da presença e a educação interdimensional são os temas do Caderno de Formação do ICE dedicado aos princípios educativos do Modelo Escola da Escolha (Musiau, 2025, p. 62). O ICE elaborou, para o ensino médio em período integral, a Escola da Escolha e a Pedagogia da Presença, modelos que referenciam propostas curriculares em onze estados (Lopes, 2024, p. 8), lista em que Rondônia não figura, embora o estado tenha aderido ao modelo em 2016. O Instituto tem, desde 2003, o jovem e seu Projeto de Vida como foco, num modelo em que este é ao mesmo tempo eixo orientador e componente curricular (Braggio; Silva, 2023, p. 13). A genealogia, porém, ultrapassa o próprio ICE: a adaptação dos quatro pilares da Unesco à realidade brasileira deve-se a Antônio Carlos Gomes da Costa, autor de A presença da pedagogia, obra editada pelo Instituto Ayrton Senna (Demogalski; Silva, 2023, p. 15). As mesmas categorias circulam, assim, entre institutos empresariais distintos que disputam a formação da juventude.

Isso permite precisar o que a mediação política apenas indicou na seção 6.3.2: a internalização do modelo no aparelho estatal alcança também o vocabulário com que a norma descreve o estudante. Na leitura gramsciana adotada na seção 2.3, o Estado ampliado, constituído pelo Estado e pela sociedade civil, forma o consenso por meio de seus aparelhos de hegemonia (Borja, 2023, p. 91). O caso rondoniense mostra uma forma particular dessa atuação: a direção ideológica deixa de depender da presença de quem a formulou e passa a ser exercida pelo próprio aparelho estatal, com aparência de neutralidade técnica. Silva e Jacomini (2018, p. 931), ao examinarem a atuação do Instituto Ayrton Senna nas redes públicas, mostram que a adesão de professores e gestores aos parâmetros do instituto consolidou um "consenso passivo", sinal de que a busca pela hegemonia "não se restringe ao núcleo do Estado, mas se encontra também na sociedade civil". Em Rondônia, dá-se um passo além: o consenso, uma vez obtido, é codificado em portaria.

A codificação, contudo, não começa em 2024 nem se restringe ao programa. Dois anos antes, a Portaria SEDUC nº 3.037, de 31 de março de 2022, implantou as matrizes curriculares do Novo Ensino Médio em toda a rede estadual, apoiada no Referencial Curricular para o Ensino Médio de Rondônia, de dezembro de 2021. É nesses dois documentos que o projeto de vida, o empreendedorismo e a educação financeira ganham forma curricular.

O empreendedorismo é um dos quatro eixos estruturantes dos itinerários formativos, definido como a "mobilização de conhecimentos de diferentes áreas para empreender projetos pessoais ou produtivos articulados ao seu projeto de vida" (Rondônia, 2022, p. 7). Os eixos devem ser percorridos em sequência nas trilhas de aprofundamento, e o empreendedorismo é o último deles (Rondônia, 2022, p. 9). O componente Projeto de Vida, por sua vez, deve dar suporte aos jovens para que "desenvolvam uma postura empreendedora, ética e responsável para transitar no mundo do trabalho e na sociedade em geral" (Rondônia, 2022, p. 13), formulação que o Referencial já trazia com as mesmas palavras (Rondônia, 2021, p. 35). A sequência ilustra o que Offe, na síntese de Azevedo (2004, p. 50), atribui à política educacional sob o capitalismo: ser "um meio de garantir a sociabilidade da força de trabalho segundo os parâmetros próprios do capitalismo". O que o currículo prescreve não é apenas um conteúdo, mas a disposição com que o jovem deve se apresentar ao mercado de trabalho.

A educação financeira ocupa lugar mais discreto do que o debate nacional faria supor. Na Portaria, aparece no componente Pós-Médio, do 3º ano, que deve apoiar os estudantes "na sua preparação cognitiva, emocional e com foco ainda na educação financeira" (Rondônia, 2022, p. 16). No Referencial, figura entre os temas contemporâneos transversais, ao lado do trabalho e da educação fiscal (Rondônia, 2021, p. 620). Na Matemática, seu objetivo é descrito como indo "ao encontro do desejo em adquirir melhor qualidade de vida", e os exemplos são a conta de água que vem alta e a escolha de um plano de internet (Rondônia, 2021, p. 243). A gestão da renda escassa aparece, assim, como questão de escolha individual de consumo.

O dado mais revelador está na matriz das escolas de tempo integral, anexa à mesma Portaria. Ao lado da formação geral básica, ela prescreve, nos três anos, 240 aulas de Projeto de Vida, 120 de Tutoria, 360 de Estudo Orientado, 360 de Eletivas, Clubes de Protagonismo com 60 horas anuais e um componente chamado Avaliação Semanal, com duas aulas por semana em cada série, 240 aulas no total (Rondônia, 2022, p. 22). Sociologia, Filosofia e História têm 120 aulas cada uma no mesmo período. A Figura 7 reproduz a matriz.

**Figura 7 — Matriz curricular do Ensino Médio em tempo integral da rede estadual de Rondônia (Portaria SEDUC nº 3.037/2022, Anexo II)**

![Tabela da matriz curricular do Ensino Médio em tempo integral, com aulas semanais e anuais por série. Destacadas em amarelo as linhas de História, Sociologia e Filosofia, com 120 aulas no total cada uma, e as de Projeto de Vida e Avaliação Semanal, com 240 aulas cada uma](../Dados%20pesquisa/figuras_documentos/fig_portaria3037_matriz_integral.png)

Fonte: Rondônia (2022, p. 22). Destaques nossos.

A avaliação semanal que os professores entrevistados por Musiau descrevem como preparação para as avaliações externas (Musiau, 2025, p. 133-135) não é, portanto, prática informal das escolas nem exigência apenas do instituto. É componente curricular instituído por portaria estadual, com o dobro da carga de cada uma daquelas três disciplinas. A Portaria do programa diz o que ele é: "o simulado é uma das avaliações semanais e deve ser realizado ao final da agenda de avaliação do bimestre" (Rondônia, 2024, p. 12; Figura 6). O treino para o índice ocupa, na grade, mais tempo do que qualquer uma das disciplinas dedicadas a pensar a sociedade.

Convém delimitar o que os documentos mostram. Neles não se encontrou menção ao ICE nem a outro instituto privado: o Referencial foi elaborado por equipe da SEDUC, do Conselho Estadual de Educação e do Instituto Estadual de Desenvolvimento da Educação Profissional, no âmbito do programa federal de apoio à implementação da BNCC (Rondônia, 2021, p. 13). A convergência de vocabulário não prova autoria privada. Mostra algo de outra ordem: a gramática do projeto de vida e do empreendedorismo, que chegou à rede pelos Cadernos do ICE, tornou-se a da própria política curricular do Estado, primeiro na rede de tempo integral e, com o Novo Ensino Médio, em todo o Ensino Médio estadual.

O que a Portaria prescreve, a pesquisa de Musiau (2025) permite observar na escola. O autor entrevistou catorze gestores e professores coordenadores de área de três escolas do Programa Escola do Novo Tempo, em Ji-Paraná, Rolim de Moura e Alta Floresta do Oeste, e analisou os oito Cadernos de Formação do ICE (Musiau, 2025, p. 63-64, 68-69, 131). As entrevistas foram feitas entre 2023 e 2024 e cobrem a experiência do programa desde a implantação, em 2017.

Dois traços desse desenho importam à leitura. As três escolas foram escolhidas por terem as maiores médias do IDEB em 2017 e 2019 (Musiau, 2025, p. 63-64), o que afasta a objeção de que os achados descrevam unidades malsucedidas: eles mostram o modelo onde ele melhor funciona segundo o critério que elegeu. E o autor foi professor do programa, tendo vivido as formações e as visitas dos ciclos de acompanhamento do ICE (Musiau, 2025, p. 145). O quadro teórico da tese, que combina Certeau, Ball e Laval (Musiau, 2025, p. 9, 109, 127), não é o desta pesquisa; aproveitam-se seus achados empíricos, lidos pelas mediações, como se fez com Lopes (2024). O Quadro 4 os reúne.

**Quadro 4 — Evidências empíricas da apropriação da educação integral pela lógica empresarial no Programa Escola do Novo Tempo, segundo Musiau (2025)**

| Dimensão | Evidência | Tipo de fonte | Página |
|---|---|---|---|
| Origem da política | Em novembro de 2016, um consultor do ICE discutiu com a SEDUC o projeto de lei, a seleção, a capacitação e a avaliação de desempenho dos professores; a decisão de adotar o modelo foi tomada com o ICE e o Instituto Sonho Grande | Documentos e notícias oficiais da SEDUC | 89-90 |
| Divisão de papéis | O Estado responde pelo financiamento e pela regulação; o instituto organiza e implementa o modelo; a Lei Complementar nº 940/2017 foi regulamentada pela SEDUC em parceria com o Instituto Sonho Grande, o ICE e o Instituto Natura | Documentos oficiais | 92-93 |
| Formação dos professores | A formação inicial de 2017 foi conduzida por assessores do ICE e por egressos do modelo de Recife | Entrevista e registro do autor | 70, 95 |
| Supervisão pelo ente privado | Ciclos de acompanhamento do ICE, nos três primeiros anos, com relatórios segundo os quais os procedimentos dos professores "não estavam em acordo com a proposta do ICE" (Professora C); "era um dia tenso, pois todos ficávamos ansiosos pelo relatório" (Professor F) | Entrevistas | 106, 108, 145 |
| Gestão empresarial | PDCA depois de cada evento, metas de matrícula, coordenador administrativo-financeiro no lugar do vice-diretor, meritocracia para os protagonistas e cobrança pelo IDEB e pelo ranking (Professor E); Tecnologia de Gestão Educacional e ciclo de melhoria contínua no Caderno 8 | Entrevista e Caderno 8 | 127-130 |
| Avaliação | Avaliação semanal, em dois tempos de aula, preparatória para as avaliações externas, defendida pelo ICE e amparada pela SEDUC; sobrecarregado, o professor corrige apenas as habilidades de pior resultado (Professor A) | Entrevista e registro fotográfico | 133-135 |
| Protagonismo | Cerca de vinte estudantes escolhidos pela gestão e pelos professores como "jovens protagonistas", com camiseta de outra cor; para o Professor F, os que não a vestem "vão se sentir excluídos desse processo" | Entrevista | 112 |
| Concepção de formação | Projeto de Vida como forma de "condicionar o estudante" e "prepará-lo para o mercado de trabalho, para ser um cidadão eficiente e flexível" (Professor D); estudante formado para ser "colaborador flexível e eficiente" (Professor B); empregabilidade, sujeito empreendedor e capital humano no Caderno 1 | Entrevistas e Caderno 1 | 116, 129, 146 |
| Trabalho docente | Tutoria feita no horário de almoço ou de planejamento, "seguindo a cartilha do ICE" (Professor B); planejamento levado para casa por falta de tempo na escola | Entrevistas | 123-124, 141 |
| Tempo e espaço | Nove aulas diárias num espaço arquitetado para o ensino regular, sem atividade diferente no contraturno (Professora K) | Entrevista | 142 |

Fonte: elaboração própria a partir de Musiau (2025), nas páginas indicadas.

Nota: as letras identificam os entrevistados como na tese. O Caderno 1 e o Caderno 8 são materiais de formação do ICE analisados pelo autor.

Três achados merecem destaque, porque respondem à objeção de que a crítica ao modelo seria apenas dedução teórica. O primeiro é a supervisão. Nos ciclos de acompanhamento, uma organização privada avaliava o trabalho de servidores públicos e registrava em relatório quando os procedimentos dos professores "não estavam em acordo com a proposta do ICE" (Professora C apud Musiau, 2025, p. 108). A direção do modelo não se exercia só pela norma, mas por inspeção.

O segundo é a gestão. Um ex-gestor de uma das escolas descreve a unidade nos termos de uma empresa:

> No Programa Escola do Novo Tempo, observo que a gestão escolar segue alguns movimentos de empresa, com alguns vocabulários diferentes do meio escolar, tais como: realizar um PDCA, após um evento, cumprir metas nas matrículas, não ter um vice diretor, mas uma CAF (Coordenador Administrativo Financeiro), meritocracia para os estudantes protagonistas, cobrança excessiva nas avaliações externas, no intuito de obter uma nota expressiva no IDEB, ou seja, seguindo os moldes de uma instituição privada, preocupado em estar bem no ranking [...]. (Professor E apud Musiau, 2025, p. 127).

O terceiro é a formação. Os próprios docentes nomeiam o sujeito que o modelo produz. Para um deles, professores e estudantes vivem uma agenda tão carregada que não há tempo de questionar, "como numa fábrica, um cumpridor de ordens e metas" (Professor D apud Musiau, 2025, p. 108). O mesmo professor afirma que o Projeto de Vida "serve para mascarar as desigualdades existentes nas escolas públicas" (Professor D apud Musiau, 2025, p. 116). É, dito por quem o executa, o deslocamento que a literatura examinada a seguir identifica nos documentos.

Musiau conclui que, sem estrutura para atividades distintas no contraturno, o programa privilegia o tempo integral em detrimento da educação integral (Musiau, 2025, p. 147). O achado reencontra, na escola, a distinção conceitual estabelecida em 4.2.2: amplia-se a jornada sem que se realize a formação que lhe daria sentido.

As evidências não são unânimes, e isso também é dado. Há docentes que defendem o modelo, por entenderem que ele trabalha o estudante por inteiro ou facilita o acompanhamento pela tutoria (Musiau, 2025, p. 71-72). E o autor registra modos pelos quais os professores deixam de cumprir parte do que os Cadernos prescrevem: o acolhimento diário que não acontece todos os dias, o Estudo Orientado convertido em tempo para pôr as tarefas em dia, a Eletiva escolhida pelo que o docente domina e não pelos sonhos declarados dos estudantes (Musiau, 2025, p. 119-122). A apropriação empresarial da educação integral não é, portanto, total nem passiva. É direção que obtém adesão desigual e encontra resistência miúda no cotidiano.

Convém, por fim, delimitar o alcance temporal dessas evidências. Elas se referem ao Ensino Médio e ao período de 2017 a 2022. A continuidade dos mesmos componentes no programa de 2023 é atestada pela Portaria SEDUC nº 1.861/2024, e não pelas entrevistas.

O que essa forma faz com a desigualdade é o ponto em que a literatura converge. Por meio do projeto de vida, introduz-se na escola um conjunto de comportamentos que remetem ao nível individual as soluções para problemas sociais históricos e estruturais (Macedo; Silva, 2022 apud Lopes, 2024, p. 6). Demogalski e Silva (2023, p. 13), ao examinarem materiais do Instituto Ayrton Senna para o Novo Ensino Médio, chegam ao mesmo diagnóstico: o material restringe a função da escola "à elaboração do projeto de vida de cada jovem, sem questionar a origem e as razões das desigualdades, depositando no indivíduo a capacidade de enfrentar as reconhecidas desigualdades". Para as autoras, esses materiais promovem "a formação de um trabalhador explorável e, por outro lado, a formação de um cidadão expropriado" (Demogalski; Silva, 2023, p. 20).

Lopes (2024, p. 5) interpreta esse movimento, em registro pós-estrutural, como uma educação moral voltada a "gerenciar as subjetividades do futuro". Esta pesquisa aproveita o achado documental da autora sem adotar seu quadro teórico. Lida pelo materialismo histórico-dialético, a dimensão moral que ela descreve é direção ideológica: a produção do consenso pelo qual o estudante passa a tomar como responsabilidade pessoal o que é determinação de classe.

Os materiais de Projeto de Vida que a Secretaria de Estado da Educação elaborou para a rede permitem verificar essa leitura no caso rondoniense. Foram examinados os cadernos do professor do 1º e do 3º ano do Ensino Médio, produzidos pela Gerência de Desenvolvimento Curricular em 2026 (Rondônia, 2026c; 2026d). Convém delimitar o que eles provam. Os cadernos valem para toda a rede de Ensino Médio, e não só para as escolas de tempo integral, e não mencionam o Instituto de Corresponsabilidade pela Educação. Não demonstram, portanto, autoria privada do material. Mostram que o vocabulário prescrito pelo modelo das escolas de tempo integral é também o do componente em toda a rede.

A organização do componente é inequívoca. A dimensão profissional tem por objetivo "desenvolver as competências profissionais para empreender e contribuir para uma vida profissional realizadora", com enfoque em "conquistas pessoais, mercado de trabalho, planejamento financeiro e currículo" (Rondônia, 2026d, p. 13-14), texto que se repete no caderno do 1º ano (Rondônia, 2026c, p. 13). No 3º ano, o último bimestre é dedicado ao "Projeto de vida para empreender", com unidades como "Na pegada do negócio: caminhos do Projeto de Vida para empreender" e o estudo dos "valores constituintes da pessoa empreendedora" (Rondônia, 2026d, p. 47). Entre os objetivos está "planejar, criar e executar projetos de vida pessoal e/ou produtivos com responsabilidade social e ética para geração de renda envolvendo práticas empreendedoras de sucesso", e entre as competências, agir "de forma proativa e empreendedora e perseverando em situações de estresse, frustração, fracasso e adversidade" (Rondônia, 2026d, p. 21). A Figura 8 reproduz o quadro organizador do último bimestre.

**Figura 8 — Quadro organizador da dimensão profissional do Projeto de Vida no 3º ano do Ensino Médio da rede estadual de Rondônia (4º bimestre)**

![Recorte do quadro organizador do caderno de Projeto de Vida do 3º ano, com quatro colunas: dimensões e habilidades; objetivos, como planejar, criar e executar projetos de vida para geração de renda envolvendo práticas empreendedoras de sucesso; objetos de conhecimento, sob o título Projeto de vida para empreender, com itens como Na pegada do negócio e Por uma atitude empreendedora; e a atividade do Diagrama Espinha de peixe](../Dados%20pesquisa/figuras_documentos/fig_pv3_empreender.png)

Fonte: Rondônia (2026d, p. 47).

O ponto mais revelador está numa atividade sobre a continuidade dos estudos. A pergunta dirigida aos estudantes é: "As suas oportunidades são as mesmas das pessoas que conhece? Explique sua resposta". A orientação ao professor responde assim:

> 1. Resposta pessoal. Espera-se que os estudantes comecem a adquirir consciência de suas oportunidades socioeconômicas e busquem seus objetivos com base nelas, tendo em mente que nem todas as pessoas se encontram nas mesmas condições que eles. [...] 3 Resposta pessoal. Espera-se que os estudantes explorem suas opções e, caso a realidade que os cerca não seja favorável para que deem continuidade aos estudos, questionem o que podem fazer de diferente, sem ficar ancorados, por exemplo, na ideia de que não têm condições financeiras para estudar. Mesmo que eles demonstrem desesperança, mostre que o estudo não é a aquisição apenas de conhecimentos teóricos, mas algo dinâmico e de grande aplicação prática (Rondônia, 2026d, p. 98).

**Figura 9 — Atividade sobre a continuidade dos estudos e orientações ao professor no caderno de Projeto de Vida do 3º ano do Ensino Médio da rede estadual de Rondônia**

![Recorte do caderno de Projeto de Vida do 3º ano com as três perguntas da atividade e o quadro de orientações ao professor. Destacados em amarelo: a pergunta As suas oportunidades são as mesmas das pessoas que conhece; a orientação 1, que espera que os estudantes busquem seus objetivos com base em suas oportunidades socioeconômicas; e a orientação 3, que pede que não fiquem ancorados na ideia de que não têm condições financeiras para estudar](../Dados%20pesquisa/figuras_documentos/fig_pv3_oportunidades.png)

Fonte: Rondônia (2026d, p. 98). Destaques nossos.

O material reconhece a desigualdade e, no mesmo movimento, a converte em problema de ajuste individual: a aspiração deve adequar-se à posição socioeconômica, e o obstáculo material passa a ser uma disposição a superar. É, no material da própria rede, o deslocamento que a literatura identificou nos documentos nacionais.

O material, contudo, não é homogêneo, e isso também é dado. O mesmo caderno reproduz uma entrevista em que se afirma que "a nossa desigualdade aparece antes de o sujeito ingressar no mercado de trabalho e na escolarização" e que a sua redução não está "exclusivamente" na escola (Souza, 2019 apud Rondônia, 2026d, p. 60-61). Em outra unidade, apresenta a narrativa do fim do emprego tradicional como "veiculada por setores ligados ao grande capital", que traz acoplada "a precarização do trabalho" (Rondônia, 2026d, p. 104), como mostra a Figura 10.

**Figura 10 — Leitura crítica do discurso do fim do emprego no caderno de Projeto de Vida do 3º ano do Ensino Médio da rede estadual de Rondônia**

![Recorte do caderno de Projeto de Vida do 3º ano, seção Construindo os próprios caminhos. Destacado em amarelo o trecho segundo o qual a narrativa do fim do emprego tradicional vem sendo veiculada por setores ligados ao grande capital, influencia a desregulamentação do mercado de trabalho e traz acoplada a precarização do trabalho](../Dados%20pesquisa/figuras_documentos/fig_pv3_precarizacao.png)

Fonte: Rondônia (2026d, p. 104). Destaques nossos.

Os textos críticos entram como material de leitura; a estrutura do componente, com suas dimensões, competências e objetivos, permanece a do empreendedorismo. O caderno abre espaço para uma crítica que sua organização não incorpora, e o que prevalece em sala depende da mediação do professor, como mostraram as entrevistas de Musiau.

É nesse ponto que as duas políticas examinadas se encontram na mesma pessoa. Braggio e Silva (2023, p. 17) advertem: "Entre os alunos de baixa renda, por exemplo, que buscam se inserir precocemente no mercado de trabalho, as escolhas podem ser relacionadas diretamente às necessidades econômicas". O estudante de baixa renda a que as autoras se referem pertence ao mesmo estrato que o Bolsa Família alcança. Uma política garante-lhe a subsistência; a outra atribui-lhe a responsabilidade por um futuro cujas "escolhas" a necessidade econômica já conformou. A relação entre as duas não é de alternativa, mas de complementaridade contraditória, ponto que a seção 6.5 retoma.

Duas cautelas delimitam o alcance desta leitura. A primeira é que a Portaria é a política prescrita, não a praticada. Como adverte Lopes (2024, p. 15), "não há garantias de que as prescrições curriculares atribuídas ao projeto de vida sejam praticadas tal e qual foram normatizadas", e esta pesquisa não observou salas de aula. As entrevistas reunidas por Musiau (2025) reduzem essa distância para o Ensino Médio entre 2017 e 2022, mas não a eliminam para o programa de 2023.

A segunda cautela é de escopo. A literatura nacional mostra que o empreendedorismo e a parceria público-privada aparecem nos documentos estaduais como "caminhos para o Novo Ensino Médio" (Braggio; Silva, 2023, p. 16), e o Referencial Curricular e a Portaria nº 3.037/2022, examinados acima, confirmam essa presença em Rondônia. Os cadernos de Projeto de Vida da rede, examinados acima, mostram que o eixo chega ao material do professor, embora não mostrem como é trabalhado em sala. Registre-se, por fim, que o levantamento nacional de Braggio e Silva (2023, p. 14) não incluiu Rondônia, por indisponibilidade dos documentos do estado. A leitura da norma rondoniense aqui apresentada preenche, em escala modesta, essa lacuna.

Do conjunto dessa análise decorre a leitura mais delicada desta mediação, que convém enunciar como interpretação e não como constatação: o conjunto das evidências permite compreender a educação integral rondoniense como uma ideia contra-hegemônica reconfigurada por uma racionalidade neoliberal. Trata-se, em termos gramscianos, de um transformismo: uma demanda de potencial emancipador é absorvida pela ordem que ela poderia contestar e convertida em instrumento da própria reprodução dessa ordem. A possibilidade emancipatória que a hipótese reconhece na educação integral não é falseada pelos dados. O que a análise sugere é que a forma concreta assumida no Estado o mantém, em larga medida, por realizar. A distinção importa porque preserva o núcleo da hipótese, ao mesmo tempo que a complexifica: a sustentabilidade social efetiva permanece uma possibilidade da educação integral como projeto, mas uma possibilidade que a implementação rondoniense, ao adotar uma concepção formativa de origem privada e orientação mercantil, deixa em larga medida por realizar.

Há um modo de submeter essa leitura à prova que não depende de aderir à crítica aqui formulada. A própria Lei Complementar nº 1.214, de 2023, declara, no artigo 1º, que o programa se destina à articulação entre modelo pedagógico e modelo de gestão para fins de elevação dos índices de desempenho. O critério é, ele mesmo, o da racionalidade gerencial que se vem descrevendo. Cabe, então, perguntar o que o programa realiza segundo o padrão que escolheu para si.

Os dados para responder foram fornecidos pela Gerência de Educação Integral da Secretaria de Estado da Educação (Rondônia, 2026b). A Tabela 11 reúne o Índice de Desenvolvimento da Educação Básica do Ensino Médio nas escolas do Programa Escola do Novo Tempo, desde o ano de implantação.

**Tabela 11 — Índice de Desenvolvimento da Educação Básica do Ensino Médio nas escolas do Programa Escola do Novo Tempo em Rondônia (2017–2023)**

| Município | Escola | 2017 | 2019 | 2021 | 2023 |
|---|---|---|---|---|---|
| Alta Floresta D'Oeste | Juscelino Kubitschek de Oliveira | 5,0 | 5,5 | 5,4 | 5,4 |
| Ariquemes | Heitor Villa-Lobos | 4,9 | 4,8 | — | 5,1 |
| Buritis | Marechal Rondon | — | 4,4 | — | 4,6 |
| Cacoal | Clodoaldo Nunes de Almeida | — | — | — | 4,0 |
| Cacoal | Josino Brito | — | 4,9 | 4,8 | 4,7 |
| Espigão D'Oeste | 7 de Setembro | 5,1 | 5,0 | 4,8 | 5,0 |
| Guajará-Mirim | Simon Bolívar | 3,6 | 4,5 | — | 4,1 |
| Jaru | Capitão Sílvio de Farias | — | 5,5 | 5,7 | 4,5 |
| Ji-Paraná | Jovem Gonçalves Vilela | 4,0 | 4,1 | — | 4,5 |
| Ji-Paraná | Alejandro Yague Mayor | 4,8 | 6,0 | 5,6 | 5,8 |
| Porto Velho | Brasília | 4,4 | 4,9 | — | 4,7 |
| Rolim de Moura | Cândido Portinari | 5,2 | 5,7 | — | 5,1 |
| Vilhena | Marechal Rondon | 4,0 | 4,2 | 4,6 | 4,2 |

Fonte: elaboração própria a partir da resposta da Gerência de Educação Integral da SEDUC/RO ao pedido de acesso à informação, de 11 de setembro de 2026.

Nota: o travessão indica índice não divulgado para a escola no ano, e não desempenho nulo. Em 2021, o índice não foi calculado para sete das treze unidades. A relação é a das escolas que integraram o programa no período, e não coincide inteiramente com a rede atual da Tabela 4: a unidade de Vilhena deixou o programa e a de Porto Velho incorporada mais recentemente ainda não dispõe de série.

Tomadas as nove escolas com observação nos três anos comparáveis, a média sai de 4,56, em 2017, para 4,97, em 2019, e recua a 4,88, em 2023. O ganho concentra-se, portanto, na fase inicial do programa, anterior ao recorte orçamentário desta pesquisa e ainda sustentada pelo financiamento federal, que em 2019 respondia por 90,8% do gasto próprio, conforme a Tabela 6. De 2019 a 2023 não há avanço, e cinco das nove escolas recuam.

A avaliação estadual permite descer a anos consecutivos e alcançar o período mais recente. O Sistema de Avaliação Educacional de Rondônia afere proficiência em Língua Portuguesa e Matemática, e a Tabela 12 reúne seus resultados para as escolas do programa entre 2023 e 2025.

**Tabela 12 — Proficiência média e proporção de estudantes abaixo do básico nas escolas do Programa Escola do Novo Tempo, segundo o Sistema de Avaliação Educacional de Rondônia (2023–2025)**

| Ano | Proficiência em Língua Portuguesa | Abaixo do básico em Língua Portuguesa | Proficiência em Matemática | Abaixo do básico em Matemática |
|---|---|---|---|---|
| 2023 | 268,2 | 23,7% | 265,9 | 40,1% |
| 2024 | 278,2 | 16,8% | 263,9 | 44,0% |
| 2025 | 269,9 | 22,3% | 265,8 | 40,5% |

Fonte: elaboração própria a partir da resposta da Gerência de Educação Integral da SEDUC/RO ao pedido de acesso à informação, de 11 de setembro de 2026.

Nota: médias simples das doze escolas com resultado nos três anos, na escala do Sistema de Avaliação da Educação Básica. A décima terceira unidade da rede não foi avaliada em 2023.

**Gráfico 9 — Proficiência média nas escolas do Programa Escola do Novo Tempo, por área (2023–2025)**

![Proficiência média em Língua Portuguesa e em Matemática nas escolas do Programa Escola do Novo Tempo em Rondônia, entre 2023 e 2025, na escala do Sistema de Avaliação da Educação Básica](../Dados%20pesquisa/graficos_pei/saero_proficiencia_2023_2025.png)

Fonte: elaboração própria a partir da resposta da Gerência de Educação Integral da SEDUC/RO, de 11 de setembro de 2026.

O que as duas áreas descrevem é um movimento sem acumulação. Em Língua Portuguesa há ganho expressivo em 2024, de dez pontos, e perda de oito no ano seguinte, de modo que o saldo do triênio é de menos de dois pontos. Em Matemática não há sequer esse movimento: a proficiência de 2025 é praticamente a de 2023. A proporção de estudantes abaixo do básico em Matemática permanece entre 40% e 44% nos três anos, ou seja, dois em cada cinco estudantes de um programa de jornada ampliada não alcançam o patamar mínimo na área.

Não se localizou explicação oficial para a oscilação nas divulgações consultadas da Secretaria de Estado da Educação, que apresentam resultados agregados da rede, sem comentar a variação por escola ou por programa. Duas hipóteses de ordem técnica podem, porém, ser examinadas. A primeira é a troca da série avaliada. Nas edições de 2023 e de 2024, o sistema aferiu a 2ª série do ensino médio (Pontes, 2023; Santos, 2025), de modo que a alta de 2024 em Língua Portuguesa não decorre de mudança de série; para 2025, os dados fornecidos pela Secretaria não identificam a série avaliada.

A segunda hipótese é a variação na participação. A proporção média de estudantes avaliados nas escolas do programa foi de 86% em 2023, 95% em 2024 e 89% em 2025, e o pico de Língua Portuguesa coincide com a edição de maior participação, e não com a de menor. A composição dos avaliados, portanto, não explica a alta.

Resta um limite de desenho. Cada edição afere uma turma diferente de estudantes, de modo que a série compara grupos sucessivos, e não a trajetória dos mesmos jovens ao longo do programa. Três pontos em três turmas distintas não autorizam conclusão sobre o efeito da jornada ampliada. Autorizam apenas a constatação de que, no período, a política não produziu melhora acumulada e visível no indicador que a própria Secretaria elegeu para acompanhá-la.

Até aqui o exame alcançou apenas o Ensino Médio, etapa do programa de 2017. Resta o outro trilho da política, os Anos Finais do Ensino Fundamental, que o Programa de Educação Integral assumiu em 2023 e cuja avaliação dispõe de um único ano. A Tabela 13 reúne o resultado de 2025 nas doze escolas avaliadas, confrontado com a média estadual da etapa.

**Tabela 13 — Proficiência no 9º ano nas escolas do Programa de Educação Integral e no conjunto da rede estadual de Rondônia (2025)**

| Área | Escolas do programa | Rede estadual | Escolas acima da média estadual | Abaixo do básico | Escolas que alcançam o padrão proficiente |
|---|---|---|---|---|---|
| Língua Portuguesa | 244,7 | 234 | 10 de 12 | 19,5% | nenhuma |
| Matemática | 245,8 | 234 | 9 de 12 | 36,5% | nenhuma |

Fonte: elaboração própria a partir da resposta da Gerência de Educação Integral da SEDUC/RO ao pedido de acesso à informação, de 11 de setembro de 2026.

Nota: 639 estudantes previstos e 582 avaliados. O padrão de desempenho é o atribuído pela própria avaliação estadual a cada escola. Em Língua Portuguesa, as doze unidades são classificadas no padrão básico; em Matemática, dez no básico e duas abaixo do básico.

O resultado é de dupla face, e convém reter as duas. As escolas do programa superam a média da rede estadual em ambas as áreas, e em dez das doze unidades no caso da leitura, o que não é pouco e não deve ser descartado. Ao mesmo tempo, nenhuma das doze alcança o padrão proficiente em nenhuma das áreas, e duas ficam abaixo do básico em Matemática, onde mais de um terço dos estudantes não atinge o patamar mínimo.

As escolas de jornada ampliada apresentam, portanto, resultados superiores aos da rede comum, sem alcançarem o patamar que o modelo anuncia. Vale, contudo, a mesma cautela: a comparação com a média estadual não é um contrafactual. As escolas do programa não foram sorteadas, e as unidades selecionadas para a jornada ampliada podem diferir das demais em infraestrutura, composição do corpo docente e perfil socioeconômico do alunado, fatores que esta pesquisa não controla.
Os indicadores de desempenho dizem o que os estudantes aprendem, mas não quantos permanecem. A banca de qualificação apontou que acesso, permanência e trajetória escolar apareciam com pouca força nesta análise. As taxas de rendimento que o INEP publica por escola permitem uma primeira aproximação (INEP, 2026b). A Tabela 14 reúne a aprovação, a reprovação e o abandono nas escolas da rede de educação integral e nas demais escolas estaduais de Rondônia, de 2019 a 2025, no Ensino Médio e nos Anos Finais.

**Tabela 14 — Taxas de aprovação, reprovação e abandono nas escolas da rede estadual de educação integral e nas demais escolas estaduais de Rondônia, no Ensino Médio e nos Anos Finais do Ensino Fundamental (2019–2025)**

| Etapa e ano | Aprovação P | Aprovação D | Reprovação P | Reprovação D | Abandono P | Abandono D |
|---|---|---|---|---|---|---|
| EM 2019 | 93,0% | 84,5% | 4,6% | 8,7% | 2,3% | 6,8% |
| EM 2020 | 96,7% | 90,3% | 3,2% | 6,9% | 0,1% | 2,8% |
| EM 2021 | 95,0% | 87,8% | 4,4% | 6,3% | 0,6% | 5,9% |
| EM 2022 | 94,7% | 84,9% | 2,7% | 6,9% | 2,6% | 8,2% |
| EM 2023 | 97,5% | 89,9% | 1,5% | 5,4% | 1,0% | 4,7% |
| EM 2024 | 94,9% | 89,9% | 4,4% | 5,3% | 0,8% | 4,8% |
| EM 2025 | 96,0% | 91,0% | 2,5% | 4,3% | 1,5% | 4,7% |
| AF 2019 | 96,0% | 92,6% | 2,4% | 5,4% | 1,6% | 2,1% |
| AF 2020 | 98,1% | 94,8% | 1,9% | 2,2% | 0,0% | 2,9% |
| AF 2021 | 96,9% | 95,4% | 1,7% | 2,4% | 1,3% | 2,2% |
| AF 2022 | 94,7% | 94,7% | 4,2% | 3,0% | 1,1% | 2,2% |
| AF 2023 | 98,3% | 95,8% | 1,2% | 2,6% | 0,5% | 1,5% |
| AF 2024 | 97,4% | 96,1% | 1,7% | 2,3% | 0,9% | 1,6% |
| AF 2025 | 99,1% | 96,7% | 0,4% | 1,8% | 0,5% | 1,5% |

Fonte: elaboração própria a partir das Taxas de Rendimento Escolar por escola (INEP, 2026b) e dos microdados do Censo Escolar (INEP, 2026a).

Nota: EM é o Ensino Médio e AF, os Anos Finais do Ensino Fundamental. P (programa) são as 20 escolas da rede estadual de educação integral em 2026 (lista da GEI/SEDUC), observadas em todos os anos, inclusive antes da adesão de algumas delas; D (demais) são as outras escolas estaduais de Rondônia. Cada grupo é a média das taxas das escolas ponderada pela matrícula da etapa no Censo Escolar, sem as escolas sem taxa na etapa. No Ensino Médio, entram de 13 a 18 escolas do programa e de 178 a 201 das demais; nos Anos Finais, de 9 a 11 e de 278 a 291. Em 2020 e 2021, anos de ensino remoto, as redes adotaram a continuidade curricular, e as taxas não são comparáveis às dos demais anos.

A diferença é constante no Ensino Médio. Nas escolas do programa, o abandono fica entre 0,1% e 2,6% ao longo do período; nas demais escolas estaduais, entre 2,8% e 8,2%. A aprovação passa de 93,0%, em 2019, para 96,0%, em 2025, no programa, e de 84,5% para 91,0% nas demais. Fora dos anos de ensino remoto, a vantagem se mantém: em 2022, quando o abandono sobe nas duas redes, ele chega a 2,6% no programa e a 8,2% nas demais. Nos Anos Finais, as escolas do programa também têm menos abandono e, na maior parte dos anos, menos reprovação, mas as distâncias são menores.

Lido isoladamente, o dado favorece a educação integral, e não convém descartá-lo. A escola de jornada ampliada retém mais os estudantes nela matriculados do que a rede comum. É uma informação que os indicadores de proficiência não davam e que pesa a favor da política, em especial no Ensino Médio, etapa em que o abandono é maior.

Três cautelas, contudo, limitam o alcance dessa leitura. A primeira é que a taxa de abandono não registra quem sai por transferência. O estudante que deixa a escola de tempo integral por outra, de jornada parcial, aparece como transferido, e não como evasão. Isso pesa porque a matrícula do Ensino Médio nas escolas do programa caiu de 5.198 para 3.548 entre 2019 e 2025, queda de 31,7%, enquanto nas demais escolas estaduais subiu de 47.994 para 59.219, alta de 23,4%. Taxas baixas de abandono convivem, assim, com uma rede que encolhe, e o dado disponível não permite separar a retenção dos que ficam da saída dos que não conseguem ficar.

A segunda cautela diz respeito a quem consegue ficar. Ao menos quatro dos professores e gestores entrevistados por Musiau defendem uma bolsa para os estudantes que precisam trabalhar, a fim de que permaneçam no tempo integral e não abandonem a escola por motivos econômicos (Musiau, 2025, p. 71-73). Se a jornada integral é mais difícil de sustentar para o estudante que precisa trabalhar, a escola tende a reter mais quem tem condições de permanecer nela, e a vantagem nas taxas pode exprimir, em parte, a composição do alunado. Vale aqui a advertência feita acima para a proficiência: as escolas do programa não foram sorteadas, e a comparação com a rede não é um contrafactual.

A terceira é de construção do dado. O grupo do programa reúne as escolas da rede de 2026, observadas também nos anos anteriores à adesão de algumas delas, e os anos de 2020 e 2021, de ensino remoto e continuidade curricular, não são comparáveis aos demais. Com essas ressalvas, o que a tabela autoriza é mais estrito do que uma conclusão sobre efeito. As escolas de tempo integral retêm mais quem nelas permanece, mas não mostram ampliação do acesso, pois sua matrícula de Ensino Médio diminui no período. O achado reencontra, no plano da trajetória escolar, a hipótese da inter-relação entre as duas políticas: a permanência na jornada integral depende de condições de existência que a escola, sozinha, não assegura.

Resta enunciar, com o cuidado devido, uma convergência que atravessa as duas etapas. No Ensino Médio, o recuo de 2025 coincide com o exercício em que o gasto específico caiu a R$ 6,75 milhões, o menor da série, e no Ensino Fundamental a única medição disponível encontra a política a meio caminho entre a rede comum e o padrão que ela promete. A coincidência é sugestiva e não pode ser mais do que isso. O percurso desta pesquisa não autoriza atribuir-lhe causalidade, pois não há grupo de comparação, a composição da rede mudou no período e fatores territoriais, demográficos e institucionais não foram controlados. O que se pode afirmar é mais estrito, e basta ao argumento: no período examinado, os índices que a própria lei estabeleceu como finalidade do programa não apresentaram elevação sustentada.

Esse resultado é compatível com a leitura desenvolvida acima, ainda que não a demonstre. Um modelo que desloca para o estudante a responsabilidade pelo próprio percurso, sob a forma do Projeto de Vida e do protagonismo, e que o faz enquanto o Estado reduz o investimento que lhe é próprio, encontra dificuldade para sustentar o que promete em qualquer dos dois registros: no da formação humana, que a concepção adotada deixa de lado, e no do desempenho, que ela elege. O conjunto das evidências aponta, assim, para uma reconfiguração que não se compensa por ganhos de eficiência.
Lida em seu conjunto, a mediação ideológica revela um padrão que atravessa as duas políticas. Tanto o Bolsa Família, ao expandir o gasto sob a forma da focalização condicionada, quanto o Programa de Educação Integral, ao prometer formação integral sob um desenho de mercado, operam no interior da mesma gramática neoliberal. Nenhuma das duas, em sua materialidade rondoniense, realiza plenamente o polo contra-hegemônico da sustentabilidade social, ainda que uma delas, a educação integral, carregue em sua concepção a possibilidade de fazê-lo. Resta articular as três mediações em uma síntese que permita responder à pergunta que abriu a investigação.

## 6.5 A articulação das mediações

As três mediações permitem agora enfrentar o problema formulado na introdução sem eleger uma política vencedora. O Bolsa Família e a educação integral não são equivalentes nem concorrentes: são formas de intervenção do Estado sobre dimensões distintas da reprodução social, e é na relação entre elas que suas contradições, limites e possibilidades se tornam visíveis. O confronto econômico da subseção 6.2.3 mostrou que as duas despesas se separam a partir de 2022 e que essa separação não resulta de disputa entre elas por um mesmo orçamento.

A transferência de renda incide sobre a preservação da vida e a reprodução da força de trabalho. Sua expansão é real: o valor médio por família passou de R$ 218, em 2019, para R$ 733, em 2024, a cobertura da pobreza registrada chegou a 108,5% em 2025, e o repasse acompanha a pobreza municipal quase ponto a ponto (r = 0,97). Sua forma, porém, é focalizada e condicionada, e seu alcance se detém na privação imediata: o programa ameniza a pobreza sem tocar as determinações de classe que a reproduzem, e nesse sentido acomoda as desigualdades.

A educação integral incide sobre as condições de formação dos sujeitos, e é nela que a contradição entre norma e materialidade se mostra mais aguda. A rede expandiu-se para 20 escolas em 13 municípios enquanto o gasto específico recuava 47,1% entre 2023 e 2025 e sua participação no total empenhado pela Secretaria caía de 0,50% para 0,21%. A oferta tende a ser menor onde a pobreza registrada é maior, em associação fraca (r = −0,29), e o modelo pedagógico, formulado por aparelhos privados de hegemonia, desloca para o estudante a responsabilidade por seu percurso.

É nesse quadro que a hipótese da inter-relação dialética precisa ser lida. A renda pode ajudar a manter o estudante na jornada ampliada, e a formação pode ajudá-lo a sair da pobreza e, assim, do programa. As fontes reunidas não permitem testar nenhuma das duas passagens, pois não há cruzamento público entre beneficiários e matrículas nem estudo de efeito para Rondônia.

Há, contudo, um indício que vem de dentro da própria política. Ao menos quatro dos catorze professores e gestores entrevistados por Musiau, em duas das três escolas, defendem uma bolsa para os estudantes que precisam trabalhar para ajudar a família, a fim de que permaneçam no tempo integral e não abandonem a escola por motivos econômicos (Musiau, 2025, p. 71-73). O indício não mede a relação, mas mostra que quem executa a educação integral reconhece na renda uma condição da permanência, que é a primeira passagem da hipótese.

O que as fontes mostram é um ponto de encontro: o estudante de baixa renda, cujas escolhas a necessidade econômica já conforma (Braggio; Silva, 2023, p. 17), pertence ao estrato que o Bolsa Família alcança. Uma política garante-lhe a subsistência; a outra atribui-lhe a responsabilidade pelo próprio futuro. A relação é de complementaridade contraditória.

Os limites, portanto, não são os de uma política diante da outra, mas os de ambas diante das relações que reproduzem as desigualdades. As possibilidades tampouco estão dadas. A sustentabilidade social efetiva permanece um horizonte que exige financiamento próprio e estável, formação de horizonte politécnico e presença nos territórios de maior carência, além da manutenção da renda que a torna possível. Rondônia não desconhece essa alternativa, pois formulou a educação integral politécnica na experiência de Ariquemes (Maciel et al., 2024, p. 1) e não a sustentou.

<!-- 6.5 depende de: (a) confronto econômico de 6.2.3 (redigido em 18/11/2026); (b) discussão das mediações política e ideológica com o orientador (áudio de 07/09/2026); (c) critério dele para substituir o termo 'desenho'. -->
<!-- GANCHOS de 6.2/6.3 já honrados em 6.3.1 e 6.3.2 (classificação de polo + distinção ideia/implementação do PEI). Em 6.4, retomar: BF = sobrevivência (neoliberal na forma, redistributivo no efeito); PEI-RO = ideia contra-hegemônica capturada pelo desenho neoliberal. -->
