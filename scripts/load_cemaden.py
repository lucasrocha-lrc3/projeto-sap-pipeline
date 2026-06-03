import pandas as pd
from sqlalchemy import create_engine
from dotenv import load_dotenv
import os

# Carrega variáveis do .env
load_dotenv()

# Conexão PostgreSQL
usuario = os.getenv("DB_USER")
senha = os.getenv("DB_PASSWORD")
host = os.getenv("DB_HOST")
porta = os.getenv("DB_PORT")
banco = os.getenv("DB_NAME")

engine = create_engine(
    f"postgresql+psycopg2://{usuario}:{senha}@{host}:{porta}/{banco}"
)

print("Lendo arquivo CEMADEN...")

df = pd.read_csv(
    "data/data_cemaden.csv",
    sep=";"
)

print(f"{len(df)} linhas encontradas")

print("Carregando PostgreSQL...")

df.to_sql(
    "cemaden_medicoes",
    engine,
    if_exists="replace",
    index=False
)

print("Carga concluída!")