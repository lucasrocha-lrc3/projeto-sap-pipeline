import pandas as pd
import os

from logger import log_info, log_error


def extract_data():

    caminho_arquivo = "data/vendas_sap.csv"

    try:

        # Verifica se arquivo existe
        if not os.path.exists(caminho_arquivo):
            raise FileNotFoundError(
                f"Arquivo não encontrado: {caminho_arquivo}"
            )

        # Ler CSV
        df = pd.read_csv(caminho_arquivo)

        log_info(f"{len(df)} linhas extraídas")

        log_info("Extração concluída!")

        return df

    except Exception as erro:

        log_error(f"Erro na extração: {erro}")

        return None