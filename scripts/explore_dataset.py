import pandas as pd
import os

# caminho da pasta data
data_path = "data"

# listar arquivos da pasta
arquivos = os.listdir(data_path)

print("Arquivos encontrados:")
print(arquivos)

print("\n=========================\n")

# percorrer arquivos
for arquivo in arquivos:

    # verificar se é csv
    if arquivo.endswith(".csv"):

        caminho_completo = os.path.join(data_path, arquivo)

        print(f"\nTentando ler: {arquivo}")

        try:

            # detectar separador automaticamente
            df = pd.read_csv(
                caminho_completo,
                sep=None,
                engine="python"
            )

        except Exception as erro:

            print(f"Erro ao ler {arquivo}")
            print(erro)
            continue

        print("\nPrimeiras linhas:")
        print(df.head())

        print("\nColunas:")
        print(df.columns)

        print("\nShape:")
        print(df.shape)

        print("\n=========================\n")