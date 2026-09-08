"""
Censo Escolar 2025 (INEP) - AGREGADO POR MUNICÍPIO - Rondônia (UF 11)
Gera uma tabela município a município com totais de matrícula e de tempo
integral, pronta para casar com os dados do Bolsa Família (MDS / VIS DATA),
que usam o mesmo código IBGE de 7 dígitos do município.

Dependências: pandas (e pyarrow para .parquet)
    pip install pandas pyarrow
"""
import zipfile
import pandas as pd

# --- Config -----------------------------------------------------------------
ZIP_PATH = r"C:\Users\01271726297\Downloads\microdados_censo_escolar_2025.zip"
UF_RO = 11               # código IBGE de Rondônia
SEP = ";"
ENCODING = "latin-1"

# Saídas
CSV_OUT     = "censo2025_ro_por_municipio.csv"
PARQUET_OUT = "censo2025_ro_por_municipio.parquet"


def _achar_no_zip(z, termo):
    termo = termo.lower()
    for nome in z.namelist():
        if termo in nome.lower() and nome.lower().endswith(".csv"):
            return nome
    raise FileNotFoundError(f"Não achei '{termo}' no ZIP. Confira os nomes com namelist().")


def carregar_escolas_ro(zip_path):
    """Lê o arquivo agregado por ESCOLA com os totais QT_MAT_*.
    No Censo 2025 (v2) esses totais estão em 'Tabela_Matricula_2025_V2.csv'
    (uma linha por escola), não mais no antigo 'microdados_ed_basica'."""
    with zipfile.ZipFile(zip_path) as z:
        caminho = _achar_no_zip(z, "tabela_matricula")
        with z.open(caminho) as f:
            df = pd.read_csv(f, sep=SEP, encoding=ENCODING, low_memory=False)
    df_ro = df[df["CO_UF"] == UF_RO].copy()
    print(f"[ESCOLAS] Rondônia: {len(df_ro):,} escolas")
    return df_ro


def agregar_por_municipio(df_ro):
    """
    Soma as matrículas por município. As colunas QT_MAT_* já vêm por escola
    no arquivo de ed_basica; aqui só somamos por CO_MUNICIPIO.
    Confira os nomes no DICIONÁRIO do ZIP - variam um pouco entre edições.
    """
    # Colunas de matrícula candidatas (só usa as que existirem no arquivo):
    #   QT_MAT_BAS       -> total educação básica
    #   QT_MAT_BAS_INT   -> total em tempo integral
    #   QT_MAT_INF / _INT, QT_MAT_FUND / _INT, QT_MAT_MED / _INT -> por etapa
    cols_desejadas = [
        "QT_MAT_BAS", "QT_MAT_BAS_INT",
        "QT_MAT_INF", "QT_MAT_INF_INT",
        "QT_MAT_FUND", "QT_MAT_FUND_INT",
        "QT_MAT_MED", "QT_MAT_MED_INT",
    ]
    cols_mat = [c for c in cols_desejadas if c in df_ro.columns]
    faltando = [c for c in cols_desejadas if c not in df_ro.columns]
    if faltando:
        print("AVISO - colunas não encontradas (confira o dicionário):", faltando)
    if not cols_mat:
        raise RuntimeError("Nenhuma coluna QT_MAT_* encontrada. Veja o dicionário do ZIP.")

    # garante numérico (valores ausentes viram 0)
    for c in cols_mat:
        df_ro[c] = pd.to_numeric(df_ro[c], errors="coerce").fillna(0)

    chaves = ["CO_MUNICIPIO", "NO_MUNICIPIO"]
    chaves = [k for k in chaves if k in df_ro.columns]

    agg = (
        df_ro.groupby(chaves, as_index=False)[cols_mat].sum()
    )

    # nº de escolas por município
    n_esc = df_ro.groupby(chaves, as_index=False).size().rename(columns={"size": "QT_ESCOLAS"})
    agg = agg.merge(n_esc, on=chaves, how="left")

    # --- indicadores derivados ---------------------------------------------
    if "QT_MAT_BAS" in agg and "QT_MAT_BAS_INT" in agg:
        agg["PCT_INTEGRAL_BAS"] = (
            100 * agg["QT_MAT_BAS_INT"] / agg["QT_MAT_BAS"].replace(0, pd.NA)
        ).round(2)
    if "QT_MAT_FUND" in agg and "QT_MAT_FUND_INT" in agg:
        agg["PCT_INTEGRAL_FUND"] = (
            100 * agg["QT_MAT_FUND_INT"] / agg["QT_MAT_FUND"].replace(0, pd.NA)
        ).round(2)
    if "QT_MAT_MED" in agg and "QT_MAT_MED_INT" in agg:
        agg["PCT_INTEGRAL_MED"] = (
            100 * agg["QT_MAT_MED_INT"] / agg["QT_MAT_MED"].replace(0, pd.NA)
        ).round(2)

    # chave de junção com o MDS (código IBGE de 7 dígitos)
    agg = agg.rename(columns={"CO_MUNICIPIO": "COD_IBGE_MUN"})
    agg = agg.sort_values("COD_IBGE_MUN").reset_index(drop=True)

    print(f"[AGREGADO] {len(agg)} municípios de RO (esperado: 52)")
    return agg


if __name__ == "__main__":
    escolas_ro = carregar_escolas_ro(ZIP_PATH)
    municipios = agregar_por_municipio(escolas_ro)

    municipios.to_csv(CSV_OUT, sep=";", encoding="utf-8-sig", index=False)
    municipios.to_parquet(PARQUET_OUT, index=False)
    print(f"OK - salvos:\n  {CSV_OUT}\n  {PARQUET_OUT}")

    # --- exemplo de junção com Bolsa Família (VIS DATA / MDS) ---------------
    # O VIS DATA exporta CSV por município com código IBGE. Depois de baixar:
    #
    # bf = pd.read_csv("bolsa_familia_ro_2025.csv", sep=";", encoding="latin-1")
    # bf = bf.rename(columns={"CO_MUNICIPIO_IBGE": "COD_IBGE_MUN"})   # ajuste o nome
    # base = municipios.merge(bf, on="COD_IBGE_MUN", how="left")
    # base.to_parquet("base_analise_ro_2025.parquet", index=False)
    #
    # ATENÇÃO ao dígito: o IBGE tem 7 dígitos. Se o BF vier com 6, use:
    #   bf["COD_IBGE_MUN"] = bf["COD_IBGE_6"].astype(str).str[:6]
    # e compare os 6 primeiros dígitos dos dois lados.
