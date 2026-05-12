from sqlalchemy import create_engine
from dotenv import load_dotenv
import pandas as pd
import os

from logger import log_info, log_error


def create_sales_summary():

    load_dotenv()

    DB_HOST = os.getenv("DB_HOST")
    DB_PORT = os.getenv("DB_PORT")
    DB_NAME = os.getenv("DB_NAME")
    DB_USER = os.getenv("DB_USER")
    DB_PASSWORD = os.getenv("DB_PASSWORD")

    try:

        # Conexão
        engine = create_engine(
            f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
        )

        # Ler staging
        query = "SELECT * FROM staging_vendas"

        df = pd.read_sql(query, engine)

        log_info(f"{len(df)} linhas lidas da staging")

        # Agregação
        resumo = (
            df.groupby("regiao")["valor"]
            .sum()
            .reset_index()
        )

        # Renomear coluna
        resumo = resumo.rename(columns={
            "valor": "valor_total"
        })

        # Salvar tabela analítica
        resumo.to_sql(
            "resumo_vendas",
            engine,
            if_exists="replace",
            index=False
        )

        log_info("Resumo analítico criado!")

    except Exception as erro:

        log_error(f"Erro na camada analítica: {erro}")