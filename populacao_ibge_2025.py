# -*- coding: utf-8 -*-
"""População residente ESTIMADA de 2025 dos 52 municípios de Rondônia (IBGE).

Item 10 do arquivo Ajustes (02/12/2026): os indicadores municipais são de 2025
(Cadastro Único de dezembro, transferência média do ano, Censo Escolar), e o
denominador era a população do Censo Demográfico 2022. Passa-se à estimativa de
2025, mesmo ano dos numeradores.

Fonte: IBGE, Estimativas da População, SIDRA Tabela 6579, variável 9324
(População residente estimada), período 2025, via API de agregados v3.
Saída: Dados pesquisa/populacao_ro_ibge_2025.csv (cod_ibge7, cod_ibge6, municipio, POP_2025)
"""
import json
import os
import time
import urllib.request

import pandas as pd

PROJ = os.path.dirname(os.path.abspath(__file__))
URL = ("https://servicodados.ibge.gov.br/api/v3/agregados/6579/periodos/2025/"
       "variaveis/9324?localidades=N6[N3[11]]")

for tentativa in range(5):  # a API às vezes derruba a conexão (WinError 10054)
    try:
        with urllib.request.urlopen(URL, timeout=120) as r:
            serie = json.loads(r.read().decode("utf-8"))[0]["resultados"][0]["series"]
        break
    except OSError as e:
        print("tentativa", tentativa + 1, "falhou:", e)
        time.sleep(5)
else:
    raise SystemExit("API do IBGE indisponível")
df = pd.DataFrame([{"cod_ibge7": int(s["localidade"]["id"]),
                    "municipio": s["localidade"]["nome"].replace(" - RO", ""),
                    "POP_2025": int(s["serie"]["2025"])} for s in serie])
df.insert(1, "cod_ibge6", df.cod_ibge7 // 10)
if len(df) != 52:
    raise SystemExit("esperados 52 municípios, vieram %d" % len(df))
saida = os.path.join(PROJ, "Dados pesquisa", "populacao_ro_ibge_2025.csv")
df.to_csv(saida, sep=";", index=False, encoding="utf-8-sig")
print(f"[OK] {saida}: {len(df)} municípios, {df.POP_2025.sum():,} habitantes")
