import pandas as pd

df = pd.read_csv("dados_escolas_clientes.csv")

df = df.dropna()

df = df.fillna(0)

df = df.drop_duplicates()

print(df)



df.to_csv("arquivo_tratado.csv", index = False)