from sqlalchemy import create_engine
from dotenv import load_dotenv
import os

# Carregar .env
load_dotenv()

# Variáveis
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")

try:

    # String de conexão
    engine = create_engine(
        f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
    )

    # Teste de conexão
    connection = engine.connect()

    print("Conexão com PostgreSQL realizada com sucesso!")

    connection.close()

except Exception as erro:

    print(f"Erro na conexão: {erro}")