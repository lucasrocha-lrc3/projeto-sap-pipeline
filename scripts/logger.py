import logging
import os

# Garantir que a pasta logs exista
os.makedirs("logs", exist_ok=True)

# Configuração do logger
logging.basicConfig(
    filename="logs/pipeline.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def log_info(message):

    logging.info(message)

    print(message)


def log_error(message):

    logging.error(message)

    print(message)