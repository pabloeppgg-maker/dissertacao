# -*- coding: utf-8 -*-
"""Regra única de classificação do gasto com a educação integral nos empenhos da SEDUC/RO.

ATENÇÃO AO ESCOPO (revisto em 11/09/2026). O dicionário capta DOIS programas que
coexistem: o Programa Escola do Novo Tempo (PENT, LC 940/2017, Ensino Médio) e o
Programa de Educação Integral (PEI, LC 1.214/2023, Fundamental Anos Finais e Médio).
A Gerência de Educação Integral da SEDUC confirmou, em resposta de 11/09/2026, que
ambos seguem vigentes e convivem nas mesmas escolas. A agregação é DELIBERADA: a
política é administrada como uma só e o orçamento não separa os programas — o PENT
responde por 65% a 98% do gasto nomeado, e o PEI por menos de 2% em qualquer
exercício. Não usar esta regra como medida do PEI isoladamente.

Centralizada aqui para que os scripts da série, do gráfico e da validação não
divirjam. Três classes:

  NUCLEO  gasto que só existe porque o programa existe (gratificação PENT/GIEI,
          formação no modelo, material e equipamento das escolas do programa)
  ESCOLA  repasse ordinário (PNAE, PEALE, PROAFI, Excelência, alimentação,
          transporte) dirigido a unidade que é EEEMTI — a escola o receberia
          sendo de ensino regular
  —       não é gasto do programa

Duas correções vieram da verificação do pico de 2021:

1. As siglas de repasse aparecem GRUDADAS no texto publicado ("PNAE2021",
   "FINANCEIROPROAFI"), então o padrão não pode exigir fronteira de palavra:
   com \\b esses repasses vazavam para o NUCLEO e o inflavam.

2. O projeto-atividade do programa também abriga aquisições para a rede estadual
   inteira. Como o critério é "só existe porque o programa existe", essas notas
   são excluídas nominalmente. São poucas, de valor alto, e foram revisadas uma a
   uma na lista completa dos empenhos de capital do núcleo.
"""
import re
import unicodedata
import numpy as np
import pandas as pd

PA_NUCLEO = ["2228", "2371"]

# nomes do programa ao longo do tempo; tolerante à supressão de acentuados feita
# pelo portal (EDUCACAO -> EDUCAO)
DICIONARIO = (r"NOVO ?TEMPO|EDUCA\w{0,4} INTEGRAL|ENSINO INTEGRAL|TEMPO INTEGRAL|\bPEI\b|EEEMTI|"
              r"\bPENT\b|EDUAC\w* INTEGRAL|ESCOLA DA ESCOLHA")

# SEM \b: as siglas vêm grudadas no texto do portal
REPASSE_ORDINARIO = r"PNAE|PEALE|PROAFI|EXCELENCIA|EXCELNCIA|TRANSPORTE ESCOLAR|ALIMENTACAO ESCOLAR"

# unidades fora da rede estadual do programa
FORA_DA_REDE = (r"\bEMEF\b|\bEMEIEF\b|\bEMEIEE\b|\bEMEI\b|ESCOLA MUNICIPAL|\bAPAE\b|"
                r"FAMILIA AGRICOLA|POLICIA MILITAR|COLEGIO MILITAR|\bCTPM\b")

# aquisições que atendem a rede estadual em geral ou a área administrativa,
# ainda que empenhadas no projeto-atividade do programa (revisadas uma a uma)
NE_REDE_GERAL = {
    "2019NE06097",   # monitores de vídeo — área administrativa e gerência
    "2019NE06098",   # idem
    "2020NE04132",   # conjunto aluno — unidades escolares da rede pública estadual
    "2021NE008501",  # mobiliário — demanda do NEJA e da Subgerência, para a rede
    "2021NE012128",  # microcomputadores — unidades administrativas e educacionais da rede
    "2022NE007444",  # mobiliário — unidades vinculadas à SEDUC, via coordenadorias
    "2023NE003925",  # mobiliário — unidades educacionais vinculadas à SEDUC
    "2023NE006725",  # bebedouros — unidades educacionais, sem vínculo com o programa
}


def normalizar(serie):
    """maiúsculas sem acento, para casar com o texto publicado pelo portal."""
    return serie.fillna("").map(
        lambda s: "".join(c for c in unicodedata.normalize("NFKD", str(s))
                          if not unicodedata.combining(c)).upper())


def classificar(df, col_hist="historico", col_pa="PA", col_ne="empenho"):
    """Devolve a Series de classes ('NUCLEO' | 'ESCOLA' | '—') para o DataFrame."""
    H = normalizar(df[col_hist])
    pa = df[col_pa].astype(str)
    ne = df[col_ne].astype(str)

    do_programa = H.str.contains(DICIONARIO, regex=True) | pa.isin(PA_NUCLEO)
    excluir = H.str.contains(FORA_DA_REDE, regex=True) | ne.isin(NE_REDE_GERAL)
    ordinario = H.str.contains(REPASSE_ORDINARIO, regex=True)

    return np.where(~do_programa | excluir, "—", np.where(ordinario, "ESCOLA", "NUCLEO"))


def competencia(df, col_data="dataNE", col_ano="Ano", col_mes="Mes"):
    """Competência AAAAMM de cada nota, pelo MÊS da data de empenho.

    O portal publica a data em DOIS formatos: "DD/MM/AAAA" (2021–2025) e
    "AAAA/MM/DD hh:mm:ss.fff" (2019–2020, arquivos que também não trazem o
    campo Mes). Até 14/09/2026 os scripts liam só o primeiro, e 2019 e 2020
    caíam inteiros no mês de fallback (junho), o que deslocava a deflação
    desses dois exercícios em até 1%. Devolve a Series de competências e a
    contagem de notas que ainda ficaram sem data (fallback: campo Mes, senão
    junho).
    """
    txt = df[col_data].astype(str).str.strip()
    dt = pd.to_datetime(txt, format="%d/%m/%Y", errors="coerce")
    dt = dt.fillna(pd.to_datetime(txt.str[:10], format="%Y/%m/%d", errors="coerce"))
    comp = dt.dt.strftime("%Y%m")
    falta = comp.isna()
    mes = df[col_mes].fillna(6).astype(int).map("{:02d}".format) if col_mes in df else "06"
    comp = comp.where(~falta, df[col_ano].astype(int).astype(str) + mes)
    return comp, int(falta.sum())
