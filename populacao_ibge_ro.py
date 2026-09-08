"""
POPULAÇÃO MUNICIPAL do IBGE (Censo 2022) via API SIDRA - Rondônia (UF 11)
Serve de denominador para calcular a TAXA DE COBERTURA do Bolsa Família,
tornando o cruzamento metodologicamente defensável.

Fonte: SIDRA/IBGE, Tabela 4714 (Censo Demográfico 2022), variável 93
       (População residente), nível município.

Saídas:
  populacao_ro_ibge.csv / .parquet
  (e, se já existir base_analise_ro_2025.parquet, atualiza com a taxa de cobertura)

Dependências: pandas, pyarrow  (a coleta usa urllib da biblioteca padrão)
    pip install pandas pyarrow
"""
import json
import os
import urllib.request
import pandas as pd

PASTA = r"C:\Users\01271726297\Desktop\dissertação"
POP_CSV     = fr"{PASTA}\populacao_ro_ibge.csv"
POP_PARQUET = fr"{PASTA}\populacao_ro_ibge.parquet"
BASE_PARQUET = fr"{PASTA}\base_analise_ro_2025.parquet"  # opcional (do cruzamento)

# Tabela 4714 / variável 93 (População residente) / Censo 2022 / todos os municípios
SIDRA_URL = "https://apisidra.ibge.gov.br/values/t/4714/n6/all/v/93/p/2022"


def baixar_populacao():
    print("[IBGE] consultando API SIDRA...")
    with urllib.request.urlopen(SIDRA_URL, timeout=120) as resp:
        dados = json.loads(resp.read().decode("utf-8"))

    # dados[0] é o cabeçalho descritivo; os demais são os registros
    registros = dados[1:]
    df = pd.DataFrame([
        {"COD_IBGE_MUN": int(r["D1C"]),
         "NO_MUNICIPIO_IBGE": r["D1N"],
         "POP_2022": pd.to_numeric(r["V"], errors="coerce")}
        for r in registros
    ])

    # filtra Rondônia (código começa com 11)
    df = df[df["COD_IBGE_MUN"].astype(str).str.startswith("11")].reset_index(drop=True)
    print(f"[IBGE] municípios de RO: {len(df)} (esperado: 52)")
    print(f"[IBGE] população total RO (Censo 2022): {df['POP_2022'].sum():,.0f}")
    return df


def atualizar_base(pop):
    """Se a base do cruzamento já existir, junta a população e calcula a
    taxa de cobertura do Bolsa Família por 1.000 habitantes."""
    if not os.path.exists(BASE_PARQUET):
        print(f"[BASE] {BASE_PARQUET} ainda não existe -> só salvei a população.")
        print("       Rode primeiro o cruzar_censo_bolsafamilia_ro.py e depois este de novo.")
        return None

    base = pd.read_parquet(BASE_PARQUET)
    base = base.merge(pop[["COD_IBGE_MUN", "POP_2022"]], on="COD_IBGE_MUN", how="left")

    if "BF_FAMILIAS" in base.columns:
        # taxa de cobertura: famílias beneficiárias por 1.000 habitantes
        base["BF_COBERTURA_POR_1000HAB"] = (
            1000 * base["BF_FAMILIAS"] / base["POP_2022"].replace(0, pd.NA)
        ).round(2)

        print("\n=== Correlação com a taxa de cobertura (denominador IBGE) ===")
        cols = [c for c in ["PCT_INTEGRAL_BAS", "PCT_INTEGRAL_FUND", "PCT_INTEGRAL_MED",
                            "BF_COBERTURA_POR_1000HAB"] if c in base.columns]
        print("Pearson:")
        print(base[cols].corr(numeric_only=True).round(3).to_string())
        print("\nSpearman:")
        print(base[cols].corr(method="spearman", numeric_only=True).round(3).to_string())

    base.to_parquet(BASE_PARQUET, index=False)
    base.to_csv(BASE_PARQUET.replace(".parquet", ".csv"), sep=";",
                encoding="utf-8-sig", index=False)
    print(f"\n[BASE] atualizada com população e cobertura -> {BASE_PARQUET}")
    return base


if __name__ == "__main__":
    pop = baixar_populacao()
    pop.to_csv(POP_CSV, sep=";", encoding="utf-8-sig", index=False)
    pop.to_parquet(POP_PARQUET, index=False)
    print(f"[IBGE] salvo:\n  {POP_CSV}\n  {POP_PARQUET}")
    atualizar_base(pop)
