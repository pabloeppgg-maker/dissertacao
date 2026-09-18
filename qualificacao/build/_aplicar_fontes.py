# -*- coding: utf-8 -*-
"""Aplica (18/09/2026) a reclassificacao das fontes da Tabela 5 ao texto:
referencias, letras a/b em Brasil 2021, Tabela 5, tres paragrafos de 6.2.2,
remissao em 6.4.2 e resumo/resumen/abstract. Uso unico; mantido como registro."""
import io, os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))

# ---------------- REFERENCIAS ----------------
p = 'REFERENCIAS.md'; s = io.open(p, encoding='utf-8').read()
a = "BRASIL. Lei nº 14.284, de 29 de dezembro de 2021. Institui o Programa Auxílio Brasil. **Diário Oficial da União**: seção 1, Brasília, DF, 30 dez. 2021."
b = ("BRASIL. Lei nº 14.284, de 29 de dezembro de 2021. Institui o Programa Auxílio Brasil. **Diário Oficial da União**: seção 1, Brasília, DF, 30 dez. 2021a.\n\n"
     "BRASIL. Ministério da Economia. Secretaria do Tesouro Nacional. **Portaria nº 710, de 25 de fevereiro de 2021**. Estabelece a classificação das fontes ou destinações de recursos a ser utilizada por Estados, Distrito Federal e Municípios. Texto atualizado até a Portaria STN/MF nº 1.701, de 4 de agosto de 2025. Brasília, DF: STN, 2021b. Disponível em: https://www.gov.br/tesouronacional/pt-br/contabilidade-e-custos/federacao/fonte-ou-destinacao-de-recursos. Acesso em: 18 set. 2026.")
assert a in s; s = s.replace(a, b)
a = "RONDÔNIA. Lei Complementar nº 940, de 10 de abril de 2017."
b = ("RONDÔNIA. **Lei nº 4.337, de 24 de julho de 2018**. Dispõe sobre as Diretrizes para a elaboração da Lei Orçamentária de 2019. Porto Velho: Casa Civil, 2018. Documento SEI nº 2399646, processo nº 0005.235331/2018-56.\n\n"
     "RONDÔNIA. Lei Complementar nº 940, de 10 de abril de 2017.")
assert a in s; s = s.replace(a, b, 1)
io.open(p, 'w', encoding='utf-8').write(s)

# ---------------- citacoes Brasil, 2021 -> 2021a ----------------
for p in ['capitulos/04-bolsa-familia-educacao-integral.md', 'capitulos/06-resultados.md']:
    s = io.open(p, encoding='utf-8').read(); n = s.count('(Brasil, 2021)')
    s = s.replace('(Brasil, 2021)', '(Brasil, 2021a)'); io.open(p, 'w', encoding='utf-8').write(s)
    print(p, n, 'citacoes -> 2021a')

# ---------------- Cap. 6: 6.2.2 ----------------
p = 'capitulos/06-resultados.md'; s = io.open(p, encoding='utf-8').read()
i0 = s.index("Esse descompasso se completa quando se examina a origem dos recursos.")
i1 = s.index("Resta justificar a confiança no procedimento que identificou esse gasto.")
novo = '''Esse descompasso se completa quando se examina a origem dos recursos. O portal publica, em cada nota, o código da fonte, e a leitura desse código pelas normas que o definem permite distinguir três origens: as transferências da União por meio do FNDE, os recursos do FUNDEB e o tesouro estadual. A distinção entre as duas primeiras importa, porque o FUNDEB é, em sua quase totalidade, repartição intraestadual de impostos e transferências de impostos; a complementação da União só aparece em códigos próprios, ausentes da série. A Tabela 5 apresenta o resultado.

**Tabela 5 — Origem do gasto próprio com a política estadual de educação integral em Rondônia (2019–2025, em R$ de dezembro de 2025)**

| Exercício | Federal (FNDE) | FUNDEB | Estadual (tesouro) | Total | Federal (%) |
|---|---|---|---|---|---|
| 2019 | R$ 8,97 milhões | R$ 0,76 milhão | R$ 0,16 milhão | R$ 9,88 milhões | 90,8 |
| 2020 | R$ 11,48 milhões | — | R$ 0,10 milhão | R$ 11,58 milhões | 99,1 |
| 2021 | R$ 8,85 milhões | R$ 3,36 milhões | R$ 0,71 milhão | R$ 12,93 milhões | 68,5 |
| 2022 | R$ 8,99 milhões | — | R$ 4,99 milhões | R$ 13,98 milhões | 64,3 |
| 2023 | R$ 8,02 milhões | — | R$ 4,74 milhões | R$ 12,76 milhões | 62,9 |
| 2024 | R$ 3,38 milhões | R$ 1,28 milhão | R$ 6,13 milhões | R$ 10,79 milhões | 31,4 |
| 2025 | R$ 2,14 milhões | — | R$ 4,61 milhões | R$ 6,75 milhões | 31,7 |

Fonte: elaboração própria a partir dos registros de execução orçamentária da UG 160001 (SEDUC/RO), Portal da Transparência do Estado de Rondônia (Rondônia, 2026a); classificação dos códigos de fonte pela Lei nº 4.337/2018 (Rondônia, 2018) e pela Portaria STN nº 710/2021 (Brasil, 2021b); deflação pelo IPCA (IBGE), reais de dezembro de 2025.

Nota: a coluna FUNDEB reúne os códigos 18 (2019–2022) e 540 (2023–2025), que registram a repartição intraestadual do fundo; nenhuma nota da série corre pelos códigos da complementação da União (541 a 543). O travessão indica ausência de nota na origem no exercício.

**Gráfico 9 — Composição do gasto próprio com a política estadual de educação integral segundo a origem da fonte (2019–2025, em R$ de dezembro de 2025)**

![Composição do gasto próprio com a política estadual de educação integral em Rondônia entre 2019 e 2025, segundo a origem federal, do FUNDEB ou do tesouro estadual da fonte de recurso](../Dados%20pesquisa/graficos_pei/origem_fonte_pei.png)

Fonte: elaboração própria a partir dos registros de execução orçamentária da UG 160001 (SEDUC/RO); deflação pelo IPCA (IBGE), reais de dezembro de 2025.

O que a decomposição revela é uma substituição de fonte dentro de um total que encolhe. Em 2019 e 2020, o gasto próprio da política era quase inteiramente federal, com 90,8% e 99,1% de participação do FNDE, complementados pelo FUNDEB no primeiro exercício. A inflexão ocorre em 2022, quando o tesouro estadual passa a cobrir R$ 4,99 milhões da gratificação docente pela fonte vinculada à manutenção e ao desenvolvimento do ensino, e a participação federal cai a 64,3%. Ela recua em seguida para 62,9%, em 2023, e para 31,4% e 31,7%, em 2024 e 2025. A retirada federal antecede, portanto, a Lei Complementar nº 1.214/2023, e o tesouro estadual passa a responder pela maior parte do custeio de uma política que a lei de 2023 se propunha a ampliar.

A leitura desse deslocamento exige cuidado. Poderia ser lido como estadualização virtuosa do programa, com o ente que o institui assumindo seu financiamento. Os valores absolutos desautorizam essa interpretação. O aporte do tesouro cresce de R$ 0,16 milhão, em 2019, para R$ 4,61 milhões, em 2025, mas o recuo federal no mesmo intervalo é de R$ 8,97 milhões para R$ 2,14 milhões, e o FUNDEB, presente em 2019, 2021 e 2024, não compensa a diferença em nenhum exercício. O estado assume parcela maior de um bolo que se reduziu, e não financia uma expansão.

Convém explicitar como a origem foi decidida, porque uma versão anterior desta série deixava indeterminados cerca de dois terços do gasto de 2021 e 2022. O portal registra a fonte por um código cuja estrutura a legislação orçamentária define. Até 2022, a Lei nº 4.337/2018, que fixou as diretrizes orçamentárias de 2019, estabelece no artigo 5º, § 8º, o primeiro dígito como grupo de destinação (1 e 3, recursos do Tesouro; 2 e 6, recursos de outras fontes, respectivamente do exercício corrente e de exercícios anteriores) e, no § 9º, os dois dígitos seguintes como especificação da fonte, entre elas 12, recursos destinados à manutenção e ao desenvolvimento do ensino, 18, recursos transferidos pelo FUNDEB, e 21, transferência de recursos do FNDE (Rondônia, 2018). Os seis dígitos finais são detalhamento facultativo, e é só ele que falta nas notas de 2021 e 2022: a fonte, transferência do FNDE, está informada. A partir de 2023, vigora a classificação padronizada pela Secretaria do Tesouro Nacional, em que 500 designa recursos não vinculados de impostos, 540 as transferências do FUNDEB relativas a impostos e 569 outras transferências do FNDE, precedidos do dígito que identifica o exercício do recurso (Brasil, 2021b). A leitura pelas normas elimina a indeterminação e, ao mesmo tempo, corrige a classificação anterior, que tomava o código 18 por transferência federal quando ele designa o FUNDEB.

'''
s = s[:i0] + novo + s[i1:]
a = "ainda sustentada pelo financiamento federal, que em 2019 respondia por 97,8% do gasto próprio, conforme a Tabela 5."
b = "ainda sustentada pelo financiamento federal, que em 2019 respondia por 90,8% do gasto próprio, conforme a Tabela 5."
assert a in s; s = s.replace(a, b)
io.open(p, 'w', encoding='utf-8').write(s)

# ---------------- resumo / resumen / abstract ----------------
p = 'capitulos/00-pre-textuais.md'; s = io.open(p, encoding='utf-8').read()
for a, b in [("recuou de 97,8% para 31,7%", "recuou de 90,8% para 31,7%"),
             ("retrocedió del 97,8% al 31,7%", "retrocedió del 90,8% al 31,7%"),
             ("receded from 97.8% to 31.7%", "receded from 90.8% to 31.7%")]:
    assert a in s, a; s = s.replace(a, b)
io.open(p, 'w', encoding='utf-8').write(s)
print('textos atualizados')
