import pandas as pd

def validate_columns(df):

    colunas_esperadas = [
        "cliente",
        "produto",
        "valor",
        "data_venda",
        "regiao"
    ]

    colunas_faltando = []

    for coluna in colunas_esperadas:

        if coluna not in df.columns:
            colunas_faltando.append(coluna)

    if len(colunas_faltando) > 0:

        raise ValueError(
            f"Colunas faltando: {colunas_faltando}"
        )

    print("Validação de colunas concluída!")

def clean_data(df):

    # Converter data
    df["data_venda"] = pd.to_datetime(df["data_venda"])

    print("Limpeza concluída!")

    return df


def feature_engineering(df):

    # Criar coluna de mês
    df["mes"] = df["data_venda"].dt.month

    # Classificação simples
    df["classificacao"] = df["valor"].apply(
        lambda x: "alto" if x > 1000 else "baixo"
    )

    print("Feature engineering concluída!")

    return df


def aggregate_data(df):

    # Agrupar por região
    resumo = df.groupby("regiao")["valor"].sum().reset_index()

    print("Agregação concluída!")

    return resumo