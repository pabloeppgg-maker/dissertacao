"""
CRUZAMENTO FINAL - nível MUNICÍPIO, Rondônia (UF 11)
Censo Escolar 2025 (tempo integral) x Bolsa Família (VIS DATA 3 / MDS) x População IBGE

Entradas (todas já na pasta do projeto):
  - censo2025_ro_por_municipio.parquet         (agregar_censo_2025_municipio_ro.py)
  - populacao_ro_ibge.parquet                  (populacao_ibge_ro.py)
  - Dados pesquisa/dados.xlsx                  (export do VIS DATA 3, serie 2004-2026)

Período do BF usado: MÉDIA ANUAL DE 2025 (Novo Bolsa Família, coluna "a partir de
março/2023"), para alinhar com o ano de referência do Censo Escolar 2025.

Saída:
  base_analise_ro_2025.csv / .parquet   (uma linha por município)

Dependências: pandas, pyarrow, openpyxl
    pip install pandas pyarrow openpyxl
"""
from io import StringIO
import pandas as pd

PASTA = r"C:\Users\01271726297\Desktop\dissertação"
CENSO   = fr"{PASTA}\censo2025_ro_por_municipio.parquet"
POP     = fr"{PASTA}\populacao_ro_ibge.parquet"
BF_XLSX = fr"{PASTA}\Dados pesquisa\dados.xlsx"
ANO_BF  = "2025"                       # ano do BF a consolidar (média dos 12 meses)

SAIDA_CSV     = fr"{PASTA}\base_analise_ro_2025.csv"
SAIDA_PARQUET = fr"{PASTA}\base_analise_ro_2025.parquet"


def carregar_bf(path, ano):
    """Lê o export do VIS DATA (que vem todo numa coluna do Excel), filtra o ano
    e devolve a média anual de famílias e valores do Novo Bolsa Família."""
    raw = pd.read_excel(path, header=None, dtype=str)
    texto = "\n".join(raw.iloc[:, 0].dropna().tolist())
    df = pd.read_csv(StringIO(texto), dtype=str)
    df.columns = ["COD6", "MUNICIPIO", "UF", "REF",
                  "FAM_ATE2021", "FAM_2023", "VLR_ATE2021", "VLR_2023",
                  "MED_ATE2021", "MED_2023"]

    df["ANO"] = df["REF"].str[-4:]
    df = df[df["ANO"] == ano].copy()

    # famílias = inteiro; valores = pt-BR ("1.234,56")
    df["BF_FAMILIAS"] = pd.to_numeric(
        df["FAM_2023"].str.replace(r"\D", "", regex=True), errors="coerce")
    df["BF_VALOR"] = pd.to_numeric(
        df["VLR_2023"].str.replace(".", "", regex=False).str.replace(",", ".", regex=False),
        errors="coerce")

    bf = (df.groupby("COD6", as_index=False)
            .agg(BF_FAMILIAS=("BF_FAMILIAS", "mean"),
                 BF_VALOR=("BF_VALOR", "mean"),
                 N_MESES=("REF", "nunique")))
    bf["BF_FAMILIAS"] = bf["BF_FAMILIAS"].round(0)
    print(f"[BF] {len(bf)} municípios | ano {ano} | "
          f"média de {bf['N_MESES'].max()} meses por município")
    print(f"[BF] famílias beneficiárias (soma RO, média {ano}): "
          f"{bf['BF_FAMILIAS'].sum():,.0f}")
    return bf


def main():
    censo = pd.read_parquet(CENSO)
    pop   = pd.read_parquet(POP)[["COD_IBGE_MUN", "POP_2022"]]
    bf    = carregar_bf(BF_XLSX, ANO_BF)

    # chave: Censo/IBGE tem 7 dígitos; BF tem 6 -> casa pelos 6 primeiros
    censo["COD6"] = censo["COD_IBGE_MUN"].astype(str).str[:6]

    base = (censo
            .merge(pop, on="COD_IBGE_MUN", how="left")
            .merge(bf, on="COD6", how="left"))

    faltam = base["BF_FAMILIAS"].isna().sum()
    print(f"[MERGE] {len(base)} municípios | sem BF: {faltam}")
    if faltam:
        print("   sem correspondência:",
              base.loc[base["BF_FAMILIAS"].isna(), "NO_MUNICIPIO"].tolist())

    # --- taxa de cobertura (denominador IBGE) ------------------------------
    base["BF_COB_POR_1000HAB"] = (
        1000 * base["BF_FAMILIAS"] / base["POP_2022"].replace(0, pd.NA)).round(2)

    base = base.drop(columns=["COD6"])
    base.to_csv(SAIDA_CSV, sep=";", encoding="utf-8-sig", index=False)
    base.to_parquet(SAIDA_PARQUET, index=False)
    print(f"\n[OK] salvo:\n  {SAIDA_CSV}\n  {SAIDA_PARQUET}")

    # --- correlações -------------------------------------------------------
    cols = [c for c in ["PCT_INTEGRAL_BAS", "PCT_INTEGRAL_FUND", "PCT_INTEGRAL_MED",
                        "BF_COB_POR_1000HAB"] if c in base.columns]
    print("\n=== Correlação Pearson ===")
    print(base[cols].corr(numeric_only=True).round(3).to_string())
    print("\n=== Correlação Spearman ===")
    print(base[cols].corr(method="spearman", numeric_only=True).round(3).to_string())
    print("\nNota: análise ecológica (município); correlação não é causalidade.")
    return base


if __name__ == "__main__":
    main()
