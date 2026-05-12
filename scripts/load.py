from sqlalchemy import create_engine
from dotenv import load_dotenv
import os


def load_data(df):

    # Carregar .env
    load_dotenv()

    # Variáveis do banco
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



        # Salvar no PostgreSQL
        df.to_sql(
            "staging_vendas",
            engine,
            if_exists="replace",
            index=False
        )

        print("Carga no PostgreSQL concluída!")

    except Exception as erro:

        print(f"Erro na carga: {erro}")