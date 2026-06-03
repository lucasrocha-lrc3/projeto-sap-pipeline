import pandas as pd

df = pd.read_csv("data/data_cemaden.csv")

print("\nPrimeiras linhas:")
print(df.head())

print("\nColunas:")
print(df.columns.tolist())

print("\nInformações:")
print(df.info())

print("\nQuantidade de linhas e colunas:")
print(df.shape)