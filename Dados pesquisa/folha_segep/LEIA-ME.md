# Folha das gratificações da educação integral (SEGEP)

Resposta ao pedido de 18/11/2026 (e-mail à SEGEP-CGRH), autuado como **processo SEI 0031.009139/2026-07**. Pacote baixado do SEI e posto em `Dados pesquisa/SEI_0031.009139_2026_07.zip` em 02/12/2026; os arquivos estão descompactados em `originais/`.

## Tramitação

| Doc. SEI | Data | De → Para | Conteúdo |
|---|---|---|---|
| 79041960 | 24/11/2026 | — | Requerimento (o e-mail de 18/11) |
| 79042015 | 24/11/2026 | CGRH → GSUP | Encaminha para providências |
| 79185125 | 27/11/2026 | GSUP | Planilha GIEI |
| 79185193 | 27/11/2026 | GSUP | Planilha PENT |
| 79185223 | 27/11/2026 | GSUP → CGRH | Itens 1 a 3 atendidos; **Projeto Guaporé sem registro**; **itens 4 e 5** (função/escola e fonte) não disponíveis, a pedir à SEDUC |
| 79189529 | 27/11/2026 | CGRH → SEDUC-DGP | Encaminha os itens 4 e 5 à SEDUC |

## Conteúdo das planilhas

- **GIEI** (LC 1.214/2023), rubricas 416, 417 (diferença) e 440 a 444 (níveis I a VI), **abr/2024 a nov/2026**.
- **PENT** (Programa Escola do Novo Tempo), rubricas 2134 a 2147 por função (docência, técnico, gestor, coordenador etc.), **só jan a nov/2026**.
- Colunas: mês de referência, lotação de folha, nº de matrículas (servidores) por rubrica, cargo, rubrica e valor total. Sem nomes nem CPF.

## Limites

1. **Não veio nada de jan/2019 a mar/2024**, nem a gratificação do Novo Tempo antes de 2026, embora o despacho diga que o período foi contemplado. Nos empenhos, a gratificação do PENT corre o período todo no elemento 3.1.90.11.57; na folha, deve ter tido outras rubricas antes de 2026.
2. **Lotação não é fonte.** "Fundeb-Efetivos" e "Tesouro" indicam a fonte; "Técnicos Emergencial" e "Verbas rescisórias" não. A fonte exata é o item 5, agora com a SEDUC.
3. **Contagem de servidores:** quem recebe a rubrica de diferença (417, 2147) recebe também a base. `servidores_mes` soma só as rubricas base.
4. Valores pelo mês de referência da folha (maio/2024 tem pico de R$ 632 mil, provável retroativo de abril).
5. 2026 fica fora do recorte e sem valor real (o IPCA do projeto vai até dez/2025).

## A GIEI não está nos empenhos (conferido em 02/12/2026)

Nos CSVs completos de empenho da SEDUC de 2023 a 2025, nenhum histórico cita "GIEI", "Incentivo Educacional" ou a LC 1.214. Todo o elemento 3.1.90.11.57 (gratificações) é PENT: R$ 5,87 mi (2023), 6,21 mi (2024), 5,64 mi (2025), nominais. A GIEI sai, portanto, nas notas genéricas da folha, e somá-la ao gasto específico não duplica valor.

## Arquivos gerados (`python folha_segep_gratificacoes.py`, na raiz)

- `folha_gratificacoes_ei.csv`: uma linha por mês × lotação × cargo × rubrica, com valor nominal e real (dez/2025).
- `folha_resumo_mensal.csv` e `folha_resumo_anual.csv`: por programa; o anual traz servidores/mês e a parcela de cada lotação.
- `gasto_por_estudante_com_giei.csv`: Tabela 9 refeita com a GIEI somada.

| Ano | Gasto específico (empenhos) | GIEI (folha) | Soma | Por estudante: antes → com GIEI |
|---|---|---|---|---|
| 2023 | 12,76 mi | — | 12,76 mi | R$ 2.019 |
| 2024 | 10,79 mi | 3,50 mi (abr–dez) | 14,29 mi | R$ 1.689 → 2.237 |
| 2025 | 6,75 mi | 4,25 mi | 11,00 mi | R$ 1.139 → 1.856 |

R$ de dez/2025. A retração de 2023 a 2025 passa de **−47,1% para −13,8%**. Ainda é simulação: a parte de 2019 a 2023 não tem folha equivalente (a GIEI só existe a partir de 2024, mas pode haver outras gratificações fora dos empenhos).
