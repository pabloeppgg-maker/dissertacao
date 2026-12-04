# Análise do arquivo `Ajustes.docx` e revisão da versão da banca (02/12/2026)

Base: `dissertação_sugestao_banca/Ajustes.docx` (19 apontamentos em três prioridades) conferido contra os `.md` de `dissertação_sugestao_banca/capitulos/` na versão `2026-12-02-v2`. Nada foi alterado no texto da dissertação nesta análise.

**Veredito geral:** os 19 apontamentos procedem, no todo ou em parte. Nenhum aponta erro de cálculo. Dez procedem por inteiro, oito em parte (o corpo do texto já trata do ponto, e o problema está no resumo, nas conclusões ou na falta de uma explicitação) e um já está atendido (citações × referências).

## Prioridade 1

| # | Apontamento | Pertinência | O que o texto mostra | Ajuste |
|---|---|---|---|---|
| 1 | Cobertura de 108,5% e 111,8% | Procede; não é erro | Os dois números estão certos e têm o mesmo denominador (117.284 famílias em pobreza, dez/2025). Muda o numerador: 127.219 famílias atendidas em dezembro (Tabela 2) e 131.168 na média mensal de 2025 (Tabela 3 e Apêndice B). A nota da Tabela 3 diz "média mensal", mas nenhum trecho liga os dois números. | Uma frase na nota da Tabela 3 e em 6.2.1 remetendo à Tabela 2. |
| 2 | Entes federativos | Procede em parte | 6.2.3 e 3.5 separam bem União e governo estadual ("não é decisão de um único ente"). O problema está no resumo, em 7.1, 7.2 e no parágrafo final, onde "o Estado" é sujeito único de "ampliou" e "contraiu". | Dizer na Introdução e no Cap. 7 que "Estado" designa a totalidade federativa, e nomear o ente em cada decisão orçamentária. |
| 3 | Cálculo dos 91,9%, do IC e dos 3,9% | Procede | A Tabela 7 traz contagens, mas a estimativa é ponderada pelo valor empenhado, conta o repasse ordinário como acerto de pertinência e tira o intervalo de um bootstrap estratificado. Isso está só no `validacao_calculo_pei.py`. Com as contagens da tabela o leitor não chega a 91,9% (no estrato P_med, 4 de 50 são "gasto do programa"). Também não se diz como entram os duvidosos nem que houve um único julgador. | Um parágrafo de método e uma coluna de valor na Tabela 7; registrar o julgador único como limite. |
| 4 | Custo específico × custo total | Procede | "Gasto específico" (46 ocorrências) e "gasto próprio" (15) alternam como sinônimos; há ainda "investimento específico", "gasto identificável", "gasto conhecido" e "leitura ampla". O limite da folha está dito em 6.2.2, 5.4 e 7.4. | Fixar um termo, definir os demais uma vez e repetir o limite onde o número aparece sozinho. |
| 5 | Origem, norma e implementação do modelo | Procede em parte | O corpo de 6.4.2 já distingue ("a Portaria é a política prescrita, não a praticada"; "esta pesquisa não observou salas de aula"). O excesso está no título de 6.4.2 ("captura neoliberal"), no resumo ("foi apropriada") e na frase final do Cap. 7 ("ensina o jovem pobre a tomar por escolha pessoal o que é condição de classe"). | Levar a distinção em três níveis ao resumo e ao Cap. 7. |

## Prioridade 2

| # | Apontamento | Pertinência | O que o texto mostra | Ajuste |
|---|---|---|---|---|
| 6 | Operacionalização da sustentabilidade social | Procede | 3.5 define a categoria, e o Quadro 2 operacionaliza as mediações, não a categoria. "Sustentabilidade de sobrevivência", que é a conclusão sobre o Bolsa Família, não aparece no Cap. 3. Falta a ponte entre as dimensões material, biológica e simbólica e os indicadores. | Definir os dois termos em 3.5 e acrescentar ao Quadro 2, ou a um quadro novo, o critério que situa uma política em cada polo. |
| 7 | Fundamentação dos três polos | Procede em parte | 3.2 (neoliberal) tem 416 palavras, contra 755 e 871 de 3.3 e 3.4. No Quadro 1, Bresser-Pereira aparece como expoente neoliberal, o que é contestável, e os rótulos das colunas não seguem o mesmo padrão. | Ampliar 3.2 com fonte primária e rever os expoentes do Quadro 1. |
| 8 | Justificar Lowi | Procede em parte | A aplicação em 6.3 é cuidadosa (páginas, Quadro 3, linha "o que a tipologia não alcança"). Falta dizer por que uma tipologia de matriz pluralista entra num referencial histórico-crítico. O Cap. 5 e 6.1.2 citam só Souza (2006). | Um parágrafo em 5.3.2 ou 6.1.2: uso descritivo e subordinado às mediações. |
| 9 | Sensibilidade das correlações | Procede; confirmado por cálculo | Ver a seção seguinte. O r = −0,29 não resiste à retirada de um município. | Reportar a sensibilidade e rebaixar a afirmação em 6.2.1, 6.5 e 7.2. |
| 10 | População de 2022 com indicadores de 2025 | Procede | O denominador de 2022 só aparece nas fontes, sem discussão. | Justificar em nota ou refazer com as estimativas populacionais de 2025 do IBGE. |
| 11 | Grupos de escolas na análise retrospectiva | Procede em parte | As notas declaram os grupos, mas eles são três: 13 escolas do programa de 2017 (IDEB), 12 (SAERO) e as 20 da rede de 2026 aplicadas a todos os anos (rendimento e Tabela 10). | Um quadro único dos grupos e, na Tabela 14, um teste só com as escolas já aderidas em cada ano. |
| 12 | Critérios da amostra de validação | Procede | Mesmo ponto do item 3: tamanho de cada estrato, cortes de valor e semente do sorteio não estão no texto. | Resolver junto com o item 3. |
| 13 | Associação, evidência e causalidade | Procede em parte | O Cap. 6 é cauteloso. O Cap. 5 ainda fala em comparar "custos e efeitos sociais" (5.2), em indicadores que "sinalizam seus efeitos" (5.3.2) e em "efeitos reportados" (5.4). | Trocar esse vocabulário no Cap. 5. |

## Prioridade 3

| # | Apontamento | Pertinência | O que o texto mostra |
|---|---|---|---|
| 14 | Uniformizar nomenclaturas | Procede | Além do item 4: "Programa Escola do Novo Tempo", "programa de 2017" e "PENT"; "Programa de Educação Integral", "programa de 2023" e "PEI". |
| 15 | Números do resumo, tabelas e conclusões | Procede em parte | Resumo, Tabelas 5, 6, 8, 9 e 10 e Cap. 7 conferem entre si depois dos ajustes de hoje. Duas ressalvas: 6.5 usa o valor médio de 2024 (R$ 733) ao lado da cobertura de 2025, e o de 2025 é R$ 686; e o par 108,5% / 111,8% do item 1. |
| 16 | Citações × referências | Já atendido | O verificador ABNT dá `OK`: 113 referências, 123 citações distintas. |
| 17 | Observações de trabalho no Quadro 2 | Procede | A nota "será retirada da versão final" e a coluna Situação estão no texto. Há mais resíduos, listados abaixo. |
| 18 | Paginação, sumário, pré-textuais | Procede em parte | O sumário e as listas são paginados pelo script. No Quadro 2, "Implementação" e "Apêndice" quebram no meio da palavra. |
| 19 | Resumos nos três idiomas | Procede | Os três estão no limite de palavras (475, 497 e 470), mas cada um ocupa duas páginas. |

## Teste de sensibilidade das correlações (item 9)

Calculado em 02/12/2026 sobre `Dados pesquisa/bf_pobreza_municipios_2025.csv` (52 municípios; r crítico a 5% ≈ 0,273).

| Relação com a pobreza por mil hab. | Pearson | Spearman | Retirando um município por vez | Sem Porto Velho |
|---|---|---|---|---|
| Tempo integral, educação básica | −0,294 | −0,250 | de −0,318 a −0,219 | −0,284 |
| Tempo integral, ensino médio | −0,312 | −0,276 | de −0,371 a −0,230 | −0,314 |
| Famílias atendidas por mil hab. | 0,968 | 0,951 | de 0,963 a 0,974 | — |

- A associação negativa do tempo integral **perde a significância com a retirada de um único município** (Colorado do Oeste: −0,219 na educação básica e −0,230 no ensino médio).
- No ensino médio, 28 dos 52 municípios não têm nenhuma matrícula em tempo integral. Entre os 24 com oferta, r = −0,425.
- O r = 0,97 da transferência é robusto, mas em parte mecânico: as duas variáveis têm o mesmo denominador, e a entrada no programa se faz pelo cadastro. O dado mais informativo é o da Tabela 3: a razão atendidas/em pobreza cai com a pobreza (r = −0,60).
- O achado que se sustenta é o da Tabela 3 (4,5% das matrículas do ensino médio em tempo integral no quartil mais pobre, contra 12,0% a 13,4% nos demais). Convém apoiar nele, e não no coeficiente, as afirmações de 6.5 e 7.2.

## O que a revisão encontrou além do arquivo

1. **"Desfinancia" ficou forte demais.** O resumo, o *resumen* e o *abstract* concluem que o Estado "desfinancia a política de formação". Com a GIEI, a queda de 2023 a 2025 é de 13,8%, e na leitura ampla o total sobe 2,4%.
2. **O classificador e o produto técnico não alcançam a GIEI.** O "furo de 3,9%" mede o que escapa dentro dos empenhos. A GIEI (R$ 7,75 milhões em 2024 e 2025, 9,0% do gasto específico corrigido do período) está fora deles. 7.5 apresenta o classificador como instrumento de monitoramento sem essa ressalva.
3. **Trechos desatualizados:**
   - 5.3.3: "algumas dimensões permanecem por levantar, como o gasto por estudante [...] e os trechos curriculares" (os dois já foram feitos);
   - 6.2.1: "essa leitura permanece provisória [...] uma vez incorporados os dados do PEI";
   - 7.2: "o confronto econômico direto [...] e a incorporação da folha [...] ainda estão por completar";
   - 6.1: verbos no futuro ("será organizada", "pretende-se") e "capítulo teórico";
   - 6.2.1: "a banca de qualificação pediu".
4. **O fecho do Cap. 7 está dentro de 7.5.** O parágrafo final da dissertação vem depois do produto técnico, sob o título dele.
5. **6.2.2 descreve a validação duas vezes**, antes da Figura 1 e de novo antes da Tabela 7.
6. **O Cap. 6 tem 26,6 mil das 52,3 mil palavras.** Vale perguntar ao orientador se a validação do classificador e a tabela municipal vão para apêndice.
7. **5.2 se contradiz:** "abordagem qualitativa, com elementos quantitativos auxiliares" e, na frase seguinte, "abordagem mista".
8. **7.3 compara escalas que o texto declara não comparáveis:** "a política de maior potencial formativo é também a que menos recebe".

## Ordem sugerida

1. ✅ Feito em 02/12/2026 (`-v3`). Correções rápidas e sem risco: itens 1, 15, 17 e 18 e os trechos desatualizados. No item 17, a coluna Situação saiu do Quadro 2 e seus limites foram para o parágrafo seguinte.
2. ✅ Feito em 03/12/2026 (`-v4`), pendente do aval do orientador. Itens que mexem em conclusão: 2, 5, 9 e o "desfinancia"; também o achado 8 (7.3). O título de 6.4.2 ("captura neoliberal") não mudou.
3. ✅ Feito em 04/12/2026 (`2026-12-04`). Método: 3 e 12 (validação), 10 (população), 11 (grupos de escolas). O 91,9% foi reproduzido; o furo de 3,9% não tinha origem rastreável e virou 1,0% [0,0–2,9], estimado na amostra; a concordância da separação passou de 96,3% para 99,5%. Detalhes no LEIA-ME da versão.
4. ✅ Feito em 04/12/2026 (`2026-12-04-v2`; Hayek apud Silva, 2023, no `-v3`, por decisão do autor). Teoria: 6, 7 e 8.
5. ✅ Feito em 04/12/2026 (`2026-12-04-v3`). Padronização final: 4, 13, 14 e 19. **Todos os grupos do arquivo `Ajustes.docx` estão aplicados.**
