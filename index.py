import pandas as pd
import numpy as np

clientes = pd.DataFrame({
    "idade": [22, 29, 35,np.nan, 45, 120],
    "renda": [2200, 3500, 5200, 4800, np.nan, 50000],
    "acessos_mes": [2, 8,  12, 9, 15, 1],
    "cidade" : ["Manaus", "Belém", "Belém", "Manaus", "Manaus", "Belém"],
    "comprou": [0, 0, 1, 0, 1, 0]
})

#print(Clientes.describe())
#print("\nValores ausente:")
#print(Clientes.isna().sum())

clientes_limpos =clientes.copy()

clientes_limpos["idade"] = clientes_limpos["idade"].fillna(clientes_limpos["idade"].median())
clientes_limpos["renda"] = clientes_limpos["renda"].fillna(clientes_limpos["renda"].median())

print(clientes_limpos.isna().sum())
print(clientes)

clientes_encoded = pd.get_dummies(
    clientes_limpos,
    columns=["cidade"],
    dtype=int
)

#Cliente_encoded.head()
print("\n")
print(clientes_encoded.head())

from sklearn.preprocessing import StandardScaler

scaler_demo = StandardScaler()

colunas_numericas = ["idade", "renda", "acessos_mes"]

dados_padronizados = scaler_demo.fit_transform(
    clientes_limpos[colunas_numericas]
)

dados_padrao = pd.DataFrame(dados_padronizados, columns=colunas_numericas).head()

print("\n")
print(dados_padrao)

from sklearn.datasets import load_iris

iris = load_iris(as_frame=True)

df_irirs = iris.frame.copy()

print("Dimensão: ", df_irirs.shape)
print(df_irirs.head())

print("Classes: ")

for i, nome in enumerate(iris.target_names):
    print(i, "=", nome)