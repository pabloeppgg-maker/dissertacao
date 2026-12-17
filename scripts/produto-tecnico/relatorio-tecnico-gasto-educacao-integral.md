---
title: "Onde está o investimento em educação integral?"
subtitle: "Metodologia de identificação e monitoramento do gasto estadual com a educação em tempo integral em Rondônia (2019–2025)"
author: "João Pablo Claudino Lima"
date: "Porto Velho, 2026"
abstract: |
  **Relatório técnico.** Versão final, dezembro de 2026.

  **Produto técnico vinculado à dissertação** "Políticas públicas e sustentabilidade social: uma análise comparativa da intervenção do Estado e do gasto público no Bolsa Família e na educação integral em Rondônia", Programa de Pós-Graduação em Políticas Públicas, Mestrado Profissional, Universidade Federal de Rondônia (PPGPP/UNIR).

  **Orientação:** Prof. Dr. Antônio Carlos Maciel.

  **Destinatária:** Secretaria de Estado da Educação de Rondônia (SEDUC/RO), Gerência de Educação Integral (GEI).
---

# Ficha técnica do produto

| Campo | Descrição |
|---|---|
| Tipo (Resolução CONSEA nº 732/2024, art. 42, § 1º) | Relatório conclusivo de pesquisa aplicada (inciso II), acompanhado de base de dados (inciso X) e de metodologia de avaliação de política pública (inciso XIII) |
| Componentes | (1) este relatório; (2) base de dados dos empenhos da educação integral, `empenhos_educacao_integral.xlsx`, com 1.756 notas classificadas; (3) regra de identificação em Python, `regra_pei.py`, reproduzível sobre os dados abertos do Portal da Transparência |
| Finalidade | Tornar visível, e passível de acompanhamento anual, o investimento estadual na educação em tempo integral, que deixou de ter ação orçamentária própria a partir de 2024 |
| Público-alvo | Conselhos de acompanhamento e controle social do FUNDEB, órgãos de controle e sociedade civil organizada em torno da educação pública; Gerência de Educação Integral e área de planejamento da SEDUC/RO |
| Abrangência | Rede estadual de educação em tempo integral: 20 escolas, 13 municípios, 5.407 estudantes (dados da GEI, 2026) |
| Período | Exercícios de 2019 a 2025, em reais de dezembro de 2025 |
| Fonte dos dados | Registros públicos de execução orçamentária da UG 160001 (SEDUC/RO) no Portal da Transparência do Estado de Rondônia; matrículas dos microdados do Censo Escolar (INEP); folha da Gratificação de Incentivo Educacional Integral fornecida pela SEGEP |
| Replicabilidade | Integral: dados abertos, regra documentada (Apêndice B), código disponível |

# 1 Síntese para o gestor

- **O gasto próprio identificado nos empenhos caiu 47,1% em termos reais entre 2023 e 2025**, de R$ 12,76 milhões para R$ 6,75 milhões, em reais de dezembro de 2025. Somada a Gratificação de Incentivo Educacional Integral, paga em folha e ausente dos empenhos, a queda é de 13,8%, para R$ 11,00 milhões. Pelos empenhos, em 2025 o governo estadual aplicou no programa cerca de dois terços do que aplicava em 2019.
- **A queda coincide com a ampliação legal da política.** A Lei Complementar nº 1.214/2023 estendeu o tempo integral aos Anos Finais do Ensino Fundamental. Nos dois exercícios seguintes, o gasto específico recuou, e sua participação no orçamento empenhado da SEDUC, que nunca passou de 0,6%, caiu a 0,21% em 2025.
- **O gasto próprio por estudante caiu 43,6% em dois anos.** Dividido pelas matrículas em tempo integral das 20 escolas da rede, o gasto específico ficou perto de R$ 2 mil por estudante ao ano de 2019 a 2023 e caiu para R$ 1.139 em 2025, enquanto as matrículas recuavam só 6,2%. Somada a gratificação paga em folha, o recuo é de 8,1%, de R$ 2.019 para R$ 1.856, ainda maior que o das matrículas. A queda não se explica por redução do público atendido.
- **O repasse ordinário às escolas do programa superou o gasto próprio identificado nos empenhos.** Em 2025, 61,3% do que os empenhos identificam nas escolas de tempo integral é custeio comum da rede (alimentação escolar, PROAFI, PEALE), que elas receberiam se fossem escolas regulares.
- **O financiamento federal recuou antes da lei de 2023.** A participação do FNDE no gasto próprio caiu de 90,8% (2019) para 31,7% (2025), e a retirada começa em 2022. O tesouro estadual cobre hoje a maior parte de um montante menor.
- **O orçamento não mostra quanto se investe no programa de 2023.** Desde 2024 a política não tem ação orçamentária própria. Em 2025, 86% do gasto específico ainda é empenhado sob o Programa Escola do Novo Tempo, de 2017, e o de 2023 não passa de 1%. A gratificação criada em 2023 é paga desde abril de 2024 (R$ 4,25 milhões em 2025), mas em notas genéricas da folha, que não a identificam como despesa da política. A principal recomendação é recriar uma rubrica própria (seção 7).

# 2 Apresentação

Este relatório é o produto técnico da dissertação de mestrado indicada na capa. Ele cumpre o compromisso de devolutiva assumido com a SEDUC/RO e a Gerência de Educação Integral quando da solicitação de acesso aos dados da política.

O relatório oferece três coisas: uma medida do investimento estadual em educação em tempo integral entre 2019 e 2025; o método que produziu essa medida, descrito de forma que possa ser repetido; e recomendações para que esse investimento possa ser acompanhado pela sociedade e pela própria Secretaria.

A medida não é neutra, e convém dizê-lo desde o início. Na dissertação, o gasto público é lido como expressão material de escolhas políticas: o que o Estado aplica numa política, e de onde tira os recursos, revela o lugar que ela ocupa no projeto de sociedade em disputa. Por isso, o relatório não pergunta apenas quanto custa o programa. Pergunta também se o investimento acompanha a ampliação que a lei anunciou, e quem o financia.

No quadro teórico da dissertação, a medida aqui apresentada corresponde à mediação econômica da política. O que ela mostra, uma política que se expande na norma enquanto recua em recursos próprios, é lido na dissertação como indício de que a educação integral, cuja concepção de origem é emancipatória e contra-hegemônica, vem sendo conduzida por uma lógica de contenção do gasto público própria do polo neoliberal.

# 3 O problema: um gasto que o orçamento deixou de mostrar

O Estado mantém sob o nome de educação integral dois programas que convivem na mesma rede. O Programa Escola do Novo Tempo, instituído pela Lei Complementar nº 940/2017, atende o Ensino Médio. O Programa de Educação Integral, instituído pela Lei Complementar nº 1.214/2023, atende os Anos Finais do Ensino Fundamental e também o Ensino Médio (Rondônia, 2017; Rondônia, 2023). Segundo a Gerência de Educação Integral, das 20 escolas da rede, 7 estão só no programa de 2023, 8 só no de 2017 e 5 nos dois (Rondônia, 2026b).

Entre 2019 e 2023, a política dispôs de projetos-atividade praticamente exclusivos no orçamento da SEDUC (PA 2228, em 2019, e PA 2371, de 2020 a 2023). A partir de 2024, com a reformulação da estrutura programática, essa rubrica desaparece e o gasto passa a correr por ações genéricas de manutenção do ensino. Em nenhum momento o orçamento distinguiu os dois programas.

A consequência prática é que, desde 2024, nem a Secretaria nem a sociedade conseguem ler na peça orçamentária quanto se investe na educação integral. O governo estadual amplia formalmente a política e, no mesmo movimento, perde a capacidade de demonstrar quanto nela aplica.

# 4 Metodologia de identificação do gasto

## 4.1 Fonte e tratamento dos dados

Os dados são os registros de execução orçamentária da Unidade Gestora 160001 (SEDUC/RO), publicados no Portal da Transparência do Estado de Rondônia, exercícios de 2019 a 2025 (Rondônia, 2026a). O universo tem cerca de 1,13 milhão de registros de movimentação de empenho.

- **Medida:** empenho líquido, isto é, o valor empenhado mais os reforços e menos as anulações, por nota de empenho.
- **Deflação:** IPCA/IBGE, mês a mês pela data da nota, a preços de dezembro de 2025 (IBGE, 2026).
- **Cuidados de leitura dos arquivos:** os arquivos vêm sem cabeçalho e com decimal em vírgula; os de 2019 e 2020 registram a data em formato diferente (AAAA/MM/DD) dos de 2021 a 2025 (DD/MM/AAAA); o portal suprime caracteres acentuados em parte dos históricos (por exemplo, "EDUCAO" por "EDUCAÇÃO").

## 4.2 Regra de identificação

A regra classifica cada nota de empenho em uma de três classes, em quatro passos.

1. **Captar.** Seleciona-se a nota cujo histórico contém um termo do dicionário da política (Apêndice B) ou que foi empenhada nos projetos-atividade do programa (2228 e 2371).
2. **Excluir o que não pertence à rede do programa.** Afasta-se a nota destinada a unidade fora da rede estadual de tempo integral (escolas municipais, APAE, colégios militares) e as aquisições para a rede estadual inteira que, embora empenhadas no projeto-atividade do programa, não dependem dele. Oito notas desse tipo foram excluídas nominalmente, após exame um a um de todos os empenhos de capital.
3. **Separar o repasse ordinário.** A nota captada que se refere a repasse que a escola receberia sendo de ensino regular (PNAE, PEALE, PROAFI, alimentação e transporte escolar) é classificada como **repasse ordinário à escola do programa**.
4. **Classificar o restante como gasto específico.** O que resta é o gasto que só existe porque o programa existe: a gratificação dos professores em tempo integral, a formação continuada no modelo pedagógico, o material e o equipamento destinados às escolas participantes.

A distinção entre as duas classes é o centro do método. Somá-las imputaria ao programa o custeio comum da escola pública e superestimaria o esforço específico do governo estadual. O **gasto específico** é, por isso, a medida principal deste relatório.

## 4.3 Origem dos recursos

Cada nota traz o código da fonte de recursos. A origem foi decidida pela norma que define o código, e não por inferência:

- **2019 a 2022:** Lei nº 4.337/2018 (LDO 2019), art. 5º, §§ 8º e 9º. O primeiro dígito indica o grupo (tesouro ou outras fontes; exercício corrente ou anterior) e os dois seguintes a especificação: 12 para manutenção e desenvolvimento do ensino, 18 para FUNDEB e 21 para transferências do FNDE (Rondônia, 2018).
- **2023 a 2025:** classificação nacional da Secretaria do Tesouro Nacional, em que 500 designa recursos não vinculados de impostos, 540 as transferências do FUNDEB e 569 outras transferências do FNDE (Brasil, 2021, Anexos I e II).

A correspondência completa dos 16 códigos encontrados está no Apêndice C. O código 18 designa o FUNDEB, e não transferência federal: o fundo é, em sua quase totalidade, repartição intraestadual de impostos, e nenhuma nota corre pelos códigos da complementação da União.

## 4.4 Aferição da regra

Uma regra aplicada ao texto das notas pode errar, e por isso foi aferida. Sortearam-se 260 históricos distintos, em amostra estratificada por valor e por situação (classificados e não classificados), e cada um foi julgado individualmente.

**Tabela 1 — Resultado da aferição da regra de identificação**

| Indicador | Resultado |
|---|---|
| Precisão por valor (proporção corretamente atribuída à política) | 91,9% (IC 95%: 86,9% a 96,0%) |
| Gasto da política que a regra deixava escapar | 1,0% (IC 95%: 0,0% a 2,9%) |
| Concordância na separação entre gasto específico e repasse ordinário | 99,5% do valor (127 de 131 históricos) |

Fonte: elaboração própria a partir de Rondônia (2026a).

São margens que não alteram as ordens de grandeza discutidas a seguir. A base de dados traz, para cada nota, um grau de confiabilidade (alta, média ou baixa) com a justificativa, e 86% do valor está no grau alta.

# 5 Resultados, 2019–2025

## 5.1 Gasto específico e repasse ordinário

**Tabela 2 — Investimento estadual na educação em tempo integral em Rondônia, por natureza do dispêndio (2019–2025, R$ de dezembro de 2025)**

| Exercício | Gasto específico | Gasto específico com a gratificação paga em folha | Repasse ordinário às escolas | Total | Gasto específico / empenhado SEDUC |
|---|---|---|---|---|---|
| 2019 | 9,88 mi | — | 1,70 mi | 11,58 mi | 0,50% |
| 2020 | 11,58 mi | — | 6,55 mi | 18,13 mi | 0,58% |
| 2021 | 12,93 mi | — | 10,32 mi | 23,24 mi | 0,38% |
| 2022 | 13,98 mi | — | 8,56 mi | 22,54 mi | 0,43% |
| 2023 | 12,76 mi | — | 8,43 mi | 21,19 mi | 0,41% |
| 2024 | 10,79 mi | 14,29 mi | 9,31 mi | 20,10 mi | 0,30% |
| 2025 | 6,75 mi | 11,00 mi | 10,69 mi | 17,45 mi | 0,21% |

Fonte: elaboração própria a partir de Rondônia (2026a) e Rondônia (2026c); deflação pelo IPCA (IBGE, 2026).

Nota: a terceira coluna soma ao gasto específico a Gratificação de Incentivo Educacional Integral paga em folha a partir de abril de 2024 (seção 5.5); o travessão indica que ela ainda não era paga. O total e a participação no empenhado usam só o que os empenhos identificam.

**Gráfico 1 — Composição do investimento estadual na educação em tempo integral (2019–2025, R$ de dezembro de 2025)**

![](figuras/composicao_gasto_pei_2019_2025.png)

Fonte: elaboração própria a partir de Rondônia (2026a).

Três leituras decorrem da Tabela 2.

A primeira é a **escala**. Em nenhum exercício o gasto específico chegou a 0,6% do total empenhado pela SEDUC.

A segunda é a **inflexão**. O gasto específico ficou entre R$ 9,88 e R$ 13,98 milhões de 2019 a 2023 e caiu para R$ 6,75 milhões em 2025, retração real de 47,1% em relação a 2023, concentrada nos dois exercícios seguintes à lei que ampliou o programa. Somada a gratificação paga em folha, a queda é de 13,8%, e o gasto de 2024 chega a superar em 12,0% o de 2023 (seção 5.5).

A terceira é a **inversão de composição**. Em 2019, o gasto específico respondia por 85,3% do total identificado; em 2025, é o repasse ordinário que responde por 61,3%. O total, visto sem decomposição, sugere estabilidade. O que o sustenta, porém, é o custeio ordinário de uma rede com mais escolas, e não o investimento no que o programa tem de próprio.

## 5.2 Origem dos recursos

**Tabela 3 — Origem do gasto específico com a educação em tempo integral em Rondônia (2019–2025, R$ de dezembro de 2025)**

| Exercício | Federal (FNDE) | FUNDEB | Estadual (tesouro) | Total | Federal (%) |
|---|---|---|---|---|---|
| 2019 | 8,97 mi | 0,76 mi | 0,16 mi | 9,88 mi | 90,8 |
| 2020 | 11,48 mi | — | 0,10 mi | 11,58 mi | 99,1 |
| 2021 | 8,85 mi | 3,36 mi | 0,71 mi | 12,93 mi | 68,5 |
| 2022 | 8,99 mi | — | 4,99 mi | 13,98 mi | 64,3 |
| 2023 | 8,02 mi | — | 4,74 mi | 12,76 mi | 62,9 |
| 2024 | 3,38 mi | 1,28 mi | 6,13 mi | 10,79 mi | 31,4 |
| 2025 | 2,14 mi | — | 4,61 mi | 6,75 mi | 31,7 |

Fonte: elaboração própria a partir de Rondônia (2026a); classificação das fontes por Rondônia (2018) e Brasil (2021); deflação pelo IPCA (IBGE, 2026).

Nota: o travessão indica ausência de nota com essa origem no exercício.

**Gráfico 2 — Composição do gasto específico segundo a origem da fonte (2019–2025, R$ de dezembro de 2025)**

![](figuras/origem_fonte_pei.png)

Fonte: elaboração própria a partir de Rondônia (2026a), Rondônia (2018) e Brasil (2021).

Em 2019 e 2020, o gasto específico era quase inteiramente federal. A partir de 2022, o tesouro estadual passa a cobrir parte da gratificação docente pela fonte da manutenção e desenvolvimento do ensino, e a participação federal cai a cerca de um terço em 2024 e 2025.

O deslocamento não deve ser lido como estadualização que sustenta a expansão. O aporte estadual cresce de R$ 0,16 milhão para R$ 4,61 milhões, mas o recuo federal no mesmo período é de R$ 8,97 milhões para R$ 2,14 milhões. O governo estadual assume uma parte maior de um montante que encolheu, ao menos no que os empenhos identificam.

A própria lei de 2023 já previa esse deslocamento. O art. 20 da Lei Complementar nº 1.214/2023 determina que a Gratificação de Incentivo Educacional Integral seja paga com recursos do Governo do Estado (Rondônia, 2023). A lei que ampliou o programa atribuiu, assim, ao tesouro estadual o encargo da gratificação, mas essa gratificação não aparece nos empenhos: é paga em folha, como mostra a seção 5.5.

## 5.3 Qual programa o gasto financia

**Tabela 4 — Gasto específico segundo o programa nomeado na nota de empenho (2019–2025, % do gasto específico do exercício)**

| Exercício | Escola do Novo Tempo (2017) | Educação Integral (2023) | Nenhum programa nomeado |
|---|---|---|---|
| 2019 | 94,3 | 0,0 | 4,6 |
| 2020 | 98,3 | 0,0 | 1,4 |
| 2021 | 96,6 | 0,0 | 3,3 |
| 2022 | 83,2 | 0,0 | 16,8 |
| 2023 | 65,4 | 0,7 | 33,9 |
| 2024 | 90,0 | 1,5 | 8,5 |
| 2025 | 86,1 | 0,9 | 12,8 |

Fonte: elaboração própria a partir de Rondônia (2026a).

Nota: as linhas não somam 100% porque uma mesma nota pode nomear os dois programas. A coluna do Projeto Guaporé foi suprimida por responder por 1,1% em 2019, 0,3% em 2020 e nada nos exercícios seguintes.

O Programa de Educação Integral de 2023 não chega a 2% do gasto nomeado em nenhum exercício, mesmo depois de criado. A gratificação paga aos professores, que concentra o gasto específico, continua sendo empenhada sob o programa de 2017 ainda na competência de outubro de 2025. A Gratificação de Incentivo Educacional Integral, prevista no art. 19 da Lei Complementar nº 1.214/2023, não aparece em nenhum histórico de empenho do período (Rondônia, 2023).

Com os dados publicados, portanto, não é possível apurar separadamente o investimento no programa de 2023. Só a folha de pagamento o permite, e em parte (seção 5.5).

## 5.4 Gasto por estudante

**Tabela 5 — Gasto específico por estudante em tempo integral nas escolas da rede estadual (2019–2025, R$ de dezembro de 2025)**

| Exercício | Escolas com matrícula em tempo integral | Matrículas em tempo integral | Das quais no Ensino Médio | Gasto específico por estudante | Por estudante do Ensino Médio | Com a gratificação, por estudante |
|---|---|---|---|---|---|---|
| 2019 | 16 | 4.961 | 3.458 | 1.991 | 2.857 | — |
| 2020 | 19 | 5.704 | 3.872 | 2.030 | 2.991 | — |
| 2021 | 19 | 6.315 | 4.345 | 2.047 | 2.975 | — |
| 2022 | 20 | 6.275 | 4.106 | 2.228 | 3.405 | — |
| 2023 | 20 | 6.321 | 4.175 | 2.019 | 3.056 | — |
| 2024 | 20 | 6.388 | 4.006 | 1.689 | 2.693 | 2.237 |
| 2025 | 20 | 5.929 | 3.548 | 1.139 | 1.904 | 1.856 |

Fonte: elaboração própria a partir de INEP (2026), Rondônia (2026a), Rondônia (2026b) e Rondônia (2026c).

Nota: matrículas em tempo integral nos Anos Finais e no Ensino Médio das 20 escolas da rede de 2026, na data de referência do Censo de cada ano. Uma das escolas consta da relação da GEI com o código INEP 11024969; no Censo, o código da escola de mesmo nome em Alta Floresta D'Oeste é 11024968. A última coluna soma ao gasto específico a gratificação paga em folha e divide pelas mesmas matrículas; o travessão indica que ela ainda não era paga.

O gasto específico por estudante manteve-se perto de R$ 2 mil ao ano até 2023 e caiu para R$ 1.139 em 2025, recuo de 43,6%. No mesmo intervalo, as matrículas recuaram 6,2%. No Ensino Médio, etapa que concentra o gasto nomeado, o recuo foi de 37,7%. Somada a gratificação paga em folha, o gasto por estudante sobe a R$ 2.237 em 2024, acima do de 2023, e fica em R$ 1.856 em 2025, recuo de 8,1%, ainda maior que o das matrículas. A rede atende quase o mesmo número de estudantes com menos recurso próprio por estudante.

## 5.5 A gratificação paga em folha

A Superintendência Estadual de Gestão de Pessoas (SEGEP), em resposta a pedido de acesso à informação, forneceu a folha da Gratificação de Incentivo Educacional Integral a partir da competência de abril de 2024, em seis rubricas correspondentes aos níveis da gratificação e uma de diferenças (Rondônia, 2026c). Foram pagos R$ 3,31 milhões entre abril e dezembro de 2024 e R$ 4,19 milhões em 2025, em valores nominais, ou R$ 3,50 milhões e R$ 4,25 milhões em reais de dezembro de 2025. Em 2025, a gratificação alcançou, em média, cerca de 480 servidores por mês, entre professores e técnicos educacionais.

Nenhum desses valores está nos empenhos identificados neste relatório. A varredura da totalidade das notas da SEDUC de 2023 a 2025 não encontrou a gratificação em histórico algum, e todo o elemento de despesa das gratificações (3.1.90.11.57) corresponde, nesses exercícios, às notas do Programa Escola do Novo Tempo. A gratificação criada em 2023 é paga, portanto, em notas genéricas da folha da Secretaria, e somá-la ao gasto específico não conta duas vezes a mesma despesa.

**Tabela 6 — Gasto específico identificado nos empenhos e somado à gratificação paga em folha (2023–2025, R$ de dezembro de 2025)**

| Exercício | Gasto específico nos empenhos | Gratificação paga em folha | Gasto específico com a gratificação | Variação em relação a 2023 |
|---|---|---|---|---|
| 2023 | 12,76 mi | — | 12,76 mi | — |
| 2024 | 10,79 mi | 3,50 mi | 14,29 mi | +12,0% |
| 2025 | 6,75 mi | 4,25 mi | 11,00 mi | −13,8% |

Fonte: elaboração própria a partir de Rondônia (2026a) e Rondônia (2026c); deflação pelo IPCA (IBGE, 2026).

Nota: o travessão indica que a gratificação ainda não era paga. Os valores da folha seguem o mês de referência do pagamento, e os dos empenhos, a data da nota, de modo que retroativos podem deslocar valores entre meses.

A correção altera a magnitude da retração, mas não o seu sentido. O que os empenhos sozinhos apresentam como corte de 47,1% é, em boa parte, deslocamento da despesa para fora do que o orçamento identifica como próprio da política, e a retração que resta, de 13,8% em dois exercícios, ocorre depois da lei que ampliou o programa. O deslocamento agrava o problema descrito na seção 3: para saber quanto o governo estadual investe na educação integral, hoje é preciso recorrer à folha de pagamento.

Pela lotação dos servidores, cerca de 62% da gratificação de 2025 corre pela folha do FUNDEB, e o restante, quase todo, pela dos técnicos contratados em caráter emergencial, cuja fonte a lotação não informa.

# 6 Limites da medida

- **Custo identificável não é custo total.** A remuneração básica dos professores lotados nas escolas de tempo integral corre na folha geral da SEDUC e não é separável pelos empenhos. A folha obtida da SEGEP cobre a Gratificação de Incentivo Educacional Integral desde abril de 2024 (seção 5.5), mas a gratificação do Programa Escola do Novo Tempo só a partir de 2026, de modo que não se sabe se antes disso houve pagamentos fora dos empenhos.
- **Identificação pelo texto.** A partir de 2024, sem ação própria, o gasto é reconhecido pelo histórico das notas. A aferição (seção 4.4) mede o erro, mas não o elimina.
- **Detalhamento da fonte ausente em 2021 e 2022.** Cerca de dois terços das notas desses exercícios não trazem os seis dígitos finais do código de fonte. A origem foi decidida pelos três primeiros dígitos, que a norma define.
- **Programas não separáveis.** Pelo motivo exposto em 5.3, a medida é da política estadual de educação em tempo integral como um todo.
- **Rede fixa no gasto por estudante.** A Tabela 5 aplica a todos os exercícios a relação de escolas de 2026. Escolas que só depois passaram ao tempo integral entram com zero matrícula nos anos anteriores.

# 7 Recomendações à SEDUC/RO

1. **Recriar uma ação orçamentária própria para a educação em tempo integral** no Plano Plurianual e na Lei Orçamentária Anual, com subdivisão ou marcador que distinga o Programa de Educação Integral (LC nº 1.214/2023) do Programa Escola do Novo Tempo (LC nº 940/2017). É a medida que devolve ao orçamento a capacidade de mostrar o que se investe, e torna dispensável a reconstrução feita neste relatório.
2. **Registrar separadamente os dois programas vigentes.** A Lei Complementar nº 1.214/2023 revogou apenas a Lei nº 4.202/2017, do Projeto Guaporé (art. 33), e manteve a Lei Complementar nº 940/2017 (Rondônia, 2023), e a Gerência de Educação Integral confirma que os dois programas seguem em vigor (Rondônia, 2026b). O orçamento deve refletir essa convivência. A Gratificação de Incentivo Educacional Integral, instituída pelo art. 19 da lei de 2023, é paga desde abril de 2024, mas em notas genéricas da folha (seção 5.5); deve ser empenhada com histórico próprio, que a identifique como despesa da política.
3. **Padronizar o histórico das notas de empenho** do programa, com o nome oficial do programa e a identificação da escola beneficiária pelo código INEP, e publicar sempre o detalhamento completo da fonte de recursos. A relação oficial das escolas também deve ser conferida com o Censo Escolar: uma delas consta com código INEP divergente (5.4).
4. **Distinguir, nos relatórios de gestão, o gasto específico do repasse ordinário** às escolas de tempo integral, para que o custeio comum da rede não seja apresentado como investimento no programa.
5. **Acompanhar a composição do financiamento.** A retirada do financiamento federal desde 2022 precisa ser compensada ou, ao menos, registrada, sob pena de a expansão prevista em lei ocorrer com recursos decrescentes por escola.
6. **Adotar a rotina anual de monitoramento** descrita na seção 8, até que a recomendação 1 seja implementada.

# 8 Rotina anual de monitoramento

A rotina a seguir não é proposta como instrumento de gestão por resultados, mas de transparência do fundo público. Seus primeiros destinatários são os conselhos de acompanhamento e controle social do FUNDEB, os órgãos de controle e a sociedade, que hoje não conseguem ler no orçamento quanto o governo estadual aplica na educação integral.

Como usa apenas dados abertos, a rotina pode ser repetida por qualquer um desses atores, e também pela Gerência de Educação Integral ou pela área de planejamento da SEDUC, a cada exercício encerrado.

**Quadro 1 — Etapas da rotina anual de monitoramento**

| Etapa | O que fazer | Quando |
|---|---|---|
| 1. Coleta | Baixar do Portal da Transparência os empenhos da UG 160001 do exercício encerrado e, quando publicados, os microdados do Censo Escolar do mesmo ano; obter a folha da Gratificação de Incentivo Educacional Integral do exercício | Fevereiro |
| 2. Classificação | Aplicar a regra do Apêndice B (ou o script `regra_pei.py`) e revisar uma a uma as notas de capital classificadas como gasto específico | Fevereiro e março |
| 3. Aferição | Sortear ao menos 60 históricos entre os classificados e 40 entre os não classificados com termo correlato, e julgá-los | Março |
| 4. Indicadores | Calcular os indicadores do quadro seguinte, em valores reais | Março |
| 5. Publicação | Divulgar nota anual com os indicadores e a série atualizada | Primeiro semestre, antes da elaboração da LDO |

Fonte: elaboração própria.

**Quadro 2 — Indicadores propostos para o monitoramento anual**

| Indicador | Cálculo | Valor em 2025 |
|---|---|---|
| I1. Gasto específico real | Soma do empenho líquido classificado como gasto específico, em R$ constantes | R$ 6,75 mi |
| I1b. Gasto específico com a gratificação | I1 somado à Gratificação de Incentivo Educacional Integral paga em folha, em R$ constantes | R$ 11,00 mi |
| I2. Peso no orçamento da educação | I1 / total empenhado pela SEDUC | 0,21% |
| I3. Grau de especificidade | I1 / (gasto específico + repasse ordinário) | 38,7% |
| I4. Dependência federal | Parcela de I1 em fontes do FNDE | 31,7% |
| I5. Gasto específico por estudante | I1 / matrículas em tempo integral (Anos Finais e Ensino Médio) das escolas da rede, segundo o Censo Escolar | R$ 1.139 |
| I5b. Gasto específico com a gratificação, por estudante | I1b / as mesmas matrículas de I5 | R$ 1.856 |
| I6. Opacidade | Parcela de I1 cujo histórico não nomeia programa algum | 12,8% |

Fonte: elaboração própria.

# Referências

BRASIL. Ministério da Economia. Secretaria do Tesouro Nacional. **Portaria nº 710, de 25 de fevereiro de 2021**. Estabelece a classificação das fontes ou destinações de recursos a ser utilizada por Estados, Distrito Federal e Municípios. Texto atualizado até a Portaria STN/MF nº 1.701, de 4 de agosto de 2025. Brasília, DF: STN, 2021. Disponível em: https://www.gov.br/tesouronacional/pt-br/contabilidade-e-custos/federacao/fonte-ou-destinacao-de-recursos. Acesso em: 18 set. 2026.

IBGE. **Índice Nacional de Preços ao Consumidor Amplo (IPCA)**: número-índice (base: dezembro de 1993 = 100). Sistema IBGE de Recuperação Automática (SIDRA), Tabela 1737. Rio de Janeiro: IBGE, 2026. Disponível em: https://sidra.ibge.gov.br/tabela/1737. Acesso em: 23 jul. 2026.

INEP. **Microdados do Censo Escolar da Educação Básica**: 2019 a 2025. Brasília, DF: Inep, 2026. Disponível em: https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/microdados/censo-escolar. Acesso em: 18 nov. 2026.

RONDÔNIA. Controladoria-Geral do Estado. **Portal da Transparência do Estado de Rondônia**: despesas por empenho da Unidade Gestora 160001 (Secretaria de Estado da Educação), exercícios de 2019 a 2025. Porto Velho: CGE-RO, 2026a. Disponível em: https://transparencia.ro.gov.br/. Acesso em: 10 ago. 2026.

RONDÔNIA. Lei Complementar nº 940, de 10 de abril de 2017. Institui o Programa Escola do Novo Tempo no âmbito do Estado de Rondônia. **Diário Oficial do Estado de Rondônia**, Porto Velho, 10 abr. 2017.

RONDÔNIA. Lei Complementar nº 1.214, de 21 de dezembro de 2023. Institui o Programa de Educação Integral — PEI no âmbito do Estado de Rondônia e revoga a Lei nº 4.202, de 2017. **Diário Oficial do Estado de Rondônia**, Porto Velho, 21 dez. 2023.

RONDÔNIA. **Lei nº 4.337, de 24 de julho de 2018**. Dispõe sobre as Diretrizes para a elaboração da Lei Orçamentária de 2019. Porto Velho: Casa Civil, 2018. Documento SEI nº 2399646, processo nº 0005.235331/2018-56.

RONDÔNIA. Secretaria de Estado da Educação. Gerência de Educação Integral. **Resposta à solicitação de acesso às informações e aos dados**: Programa de Educação Integral (PEI). [Mensagem institucional]. Destinatário: João Pablo Claudino Lima. Porto Velho, 11 set. 2026b. 1 mensagem eletrônica e 4 anexos. Resposta a requerimento formulado com fundamento na Lei nº 12.527, de 18 de novembro de 2011.

RONDÔNIA. Superintendência Estadual de Gestão de Pessoas. **Relatórios de pagamento das gratificações da educação integral da SEDUC**: Gratificação de Incentivo Educacional Integral (abr. 2024 a nov. 2026) e gratificações do Programa Escola do Novo Tempo (jan. a nov. 2026). Porto Velho: SEGEP, 2026c. Processo SEI nº 0031.009139/2026-07, documentos 79185125, 79185193 e 79185223. Resposta a requerimento formulado com fundamento na Lei nº 12.527, de 18 de novembro de 2011.

# Apêndice A — Dicionário da base de dados

Arquivo `empenhos_educacao_integral.xlsx`, aba Empenhos: uma linha por nota de empenho captada pela regra, inclusive as excluídas, para auditoria. As abas Síntese e Critérios trazem os totais por exercício e as regras em texto.

| Coluna | Conteúdo |
|---|---|
| Nota de empenho | Número da nota, como publicado no portal |
| Exercício; Competência; Data da NE | Ano, mês de referência para a deflação e data da nota |
| Projeto-atividade (PA); PA do programa? | Código da ação e indicação se é o 2228 ou o 2371 |
| Natureza da despesa (código) | Classificação econômica da despesa |
| Fonte (código); Origem da fonte | Código publicado e origem decidida pela norma (Federal, FUNDEB, Estadual) |
| Valor nominal (R\$); Fator IPCA; Valor real dez/2025 (R\$) | Empenho líquido, fator de correção e valor corrigido (fórmula) |
| Classe | NÚCLEO (gasto específico), ESCOLA (repasse ordinário) ou EXCLUÍDO |
| Palavra-chave principal; Todas as palavras-chave | Termos do dicionário encontrados no histórico |
| Programa nomeado | Escola do Novo Tempo, Educação Integral, ambos ou nenhum |
| Natureza do objeto | Gratificação, formação, material, equipamento, repasse etc. |
| Grau de confiabilidade; Justificativa do grau | Alta (nome próprio do programa), média (termo genérico) ou baixa (só o PA) |
| Julgamento na amostra de validação | Classificação manual, quando o histórico foi sorteado |
| Histórico | Texto integral da nota |

# Apêndice B — Termos da regra de identificação

| Passo | Critério |
|---|---|
| Captar pelo histórico | NOVO TEMPO; EDUCAÇÃO INTEGRAL (com as grafias sem acento do portal); ENSINO INTEGRAL; TEMPO INTEGRAL; PEI; PENT; EEEMTI; ESCOLA DA ESCOLHA |
| Captar pelo projeto-atividade | PA 2228 (2019) e PA 2371 (2020–2023) |
| Excluir: fora da rede | EMEF, EMEIEF, EMEI, ESCOLA MUNICIPAL, APAE, FAMÍLIA AGRÍCOLA, POLÍCIA MILITAR, COLÉGIO MILITAR, CTPM |
| Excluir: aquisições para a rede geral | 2019NE06097, 2019NE06098, 2020NE04132, 2021NE008501, 2021NE012128, 2022NE007444, 2023NE003925, 2023NE006725 |
| Repasse ordinário | PNAE, PEALE, PROAFI, EXCELÊNCIA, TRANSPORTE ESCOLAR, ALIMENTAÇÃO ESCOLAR (buscados sem exigir separação de palavra, porque o portal publica siglas grudadas, como "PNAE2021") |
| Gasto específico | Toda nota captada que não foi excluída nem classificada como repasse ordinário |

# Apêndice C — Correspondência dos códigos de fonte

| Código no portal | Regime | Especificação | Origem | Norma |
|---|---|---|---|---|
| 100001005, 100001020, 100001024 | RO 2019–2022 | 00 Recursos ordinários | Estadual | Lei 4.337/2018, art. 5º, §§ 8º e 9º |
| 112000000 | RO 2019–2022 | 12 Manutenção e desenvolvimento do ensino | Estadual | idem |
| 118000000 | RO 2019–2022 | 18 FUNDEB | FUNDEB | idem |
| 221000000, 221087319, 221101087 | RO 2019–2022 | 21 FNDE, exercício corrente | Federal | idem |
| 621000000, 621101087 | RO 2019–2022 | 21 FNDE, exercícios anteriores | Federal | idem |
| 1500000001, 1500001001, 2500001001 | STN 2023–2025 | 500 Não vinculados de impostos (CO 1001 = MDE) | Estadual | Portaria STN 710/2021, Anexo I e Anexo II, Quadros 1 e 2 |
| 1540001030 | STN 2023–2025 | 540 FUNDEB, impostos | FUNDEB | idem, Anexo I |
| 1569000001, 2569000001 | STN 2023–2025 | 569 Outras transferências do FNDE | Federal | idem, Anexo I e Anexo II, Quadro 1 |
