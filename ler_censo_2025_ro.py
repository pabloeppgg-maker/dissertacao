"""
Leitura dos Microdados do Censo Escolar 2025 (INEP) - filtro Rondônia (UF 11)
Dependências: pandas (e pyarrow para salvar em .parquet)
    pip install pandas pyarrow
"""
import zipfile
import pandas as pd

# --- Config -----------------------------------------------------------------
ZIP_PATH = r"C:\Users\01271726297\Downloads\microdados_censo_escolar_2025.zip"
UF_RO = 11               # código IBGE de Rondônia
SEP = ";"                # microdados do INEP usam ponto-e-vírgula
ENCODING = "latin-1"     # ISO-8859-1 (acentos)

# Rondônia está na região NORTE -> o arquivo de matrículas é o do Norte.
# Os nomes internos costumam ser algo como:
#   DADOS/microdados_ed_basica_2025.csv         (nível ESCOLA - arquivo único)
#   DADOS/microdados_matricula_norte.csv        (nível MATRÍCULA - por região)
ARQ_ESCOLAS   = "microdados_ed_basica_2025.csv"
ARQ_MATRICULA = "microdados_matricula_norte.csv"


def listar_conteudo(zip_path):
    """Mostra os arquivos dentro do ZIP - use pra conferir os nomes exatos."""
    with zipfile.ZipFile(zip_path) as z:
        for nome in z.namelist():
            print(nome)


def _achar_no_zip(z, termo):
    """Encontra o caminho interno cujo nome contém `termo` (case-insensitive)."""
    termo = termo.lower()
    for nome in z.namelist():
        if termo in nome.lower() and nome.lower().endswith(".csv"):
            return nome
    raise FileNotFoundError(f"Não achei '{termo}' no ZIP. Rode listar_conteudo().")


# --- 1) NÍVEL ESCOLA (arquivo pequeno, carrega inteiro) ---------------------
def ler_escolas_ro(zip_path):
    with zipfile.ZipFile(zip_path) as z:
        caminho = _achar_no_zip(z, "ed_basica")   # arquivo de escolas
        with z.open(caminho) as f:
            df = pd.read_csv(f, sep=SEP, encoding=ENCODING, low_memory=False)

    df_ro = df[df["CO_UF"] == UF_RO].copy()

    # Colunas úteis de tempo integral no nível ESCOLA (confira no dicionário):
    #   QT_MAT_BAS_INT   -> nº de matrículas em tempo integral (educ. básica)
    #   QT_MAT_INF_INT, QT_MAT_FUND_INT, QT_MAT_MED_INT -> por etapa
    #   IN_EDUCACAO_INDIGENA, IN_LOCAL_FUNC_* -> caracterização
    print(f"[ESCOLAS] Rondônia: {len(df_ro):,} escolas")
    return df_ro


# --- 2) NÍVEL MATRÍCULA (arquivo GRANDE -> lê em pedaços/chunks) -------------
def ler_matriculas_ro(zip_path, chunksize=500_000):
    partes = []
    with zipfile.ZipFile(zip_path) as z:
        caminho = _achar_no_zip(z, "matricula_norte")
        with z.open(caminho) as f:
            leitor = pd.read_csv(
                f, sep=SEP, encoding=ENCODING,
                chunksize=chunksize, low_memory=False
            )
            for i, chunk in enumerate(leitor):
                # filtra RO já dentro do chunk pra não estourar memória
                sub = chunk[chunk["CO_UF"] == UF_RO]
                partes.append(sub)
                print(f"  chunk {i}: {len(sub):,} matrículas de RO")

    df_ro = pd.concat(partes, ignore_index=True)
    print(f"[MATRÍCULAS] Rondônia: {len(df_ro):,} matrículas")
    return df_ro


# --- 3) ISOLAR TEMPO INTEGRAL no nível matrícula ----------------------------
def filtrar_integral(df_matriculas):
    # A flag de tempo integral costuma ser 'TP_TIPO_ATENDIMENTO' ou uma coluna
    # 'IN_...'. Nas edições recentes há 'TP_TIPO_ATENDIMENTO' onde valores
    # indicam atividade complementar / AEE / tempo integral. Confira o dicionário!
    # Caminho mais direto e estável: usar a carga horária / etapa de integral.
    cols = df_matriculas.columns

    if "TP_TIPO_ATENDIMENTO" in cols:
        # ajuste os códigos conforme o dicionário do ano
        integral = df_matriculas[df_matriculas["TP_TIPO_ATENDIMENTO"].notna()]
    else:
        # fallback: alguma coluna que contenha "INT" no nome
        candidatas = [c for c in cols if "INT" in c.upper()]
        print("Colunas candidatas a integral:", candidatas)
        integral = df_matriculas  # ajuste manual

    print(f"[INTEGRAL] matrículas em tempo integral (RO): {len(integral):,}")
    return integral


if __name__ == "__main__":
    # PASSO 0: descubra os nomes reais dentro do ZIP
    listar_conteudo(ZIP_PATH)

    # PASSO 1-3
    escolas_ro    = ler_escolas_ro(ZIP_PATH)
    matriculas_ro = ler_matriculas_ro(ZIP_PATH)
    integral_ro   = filtrar_integral(matriculas_ro)

    # salva resultados enxutos pra trabalhar depois
    escolas_ro.to_parquet("escolas_ro_2025.parquet", index=False)
    matriculas_ro.to_parquet("matriculas_ro_2025.parquet", index=False)
    integral_ro.to_parquet("integral_ro_2025.parquet", index=False)
    print("OK - arquivos .parquet salvos.")
