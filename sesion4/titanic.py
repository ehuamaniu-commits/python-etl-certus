import pandas as pd
 
df = pd.read_csv("titanic.csv")
print(df.shape)
print(df.head(3))
print(df.dtypes)


print(df.isna().sum())
print(df["Age"].describe())
print(df["Sex"].value_counts())
print(df.sort_values("Pclass").head())


filtro = (
    (df["Survived"] == 1) &
    (df["Sex"] == "male") &
    (df["Pclass"] == 3) &
    (df["Age"] > 20)
)
seleccion = df.loc[filtro]
print(len(seleccion))


df["Menor"] = "Sin dato"
df.loc[df["Age"] < 18, "Menor"] = "Sí"
df.loc[df["Age"] >= 18, "Menor"] = "No"
 
print(df["Menor"].value_counts())

from pathlib import Path
 
salida = Path("salida")
salida.mkdir(exist_ok=True)
ruta = salida / "pasajeros.csv"
df.to_csv(ruta, index=False)
control = pd.read_csv(ruta)
print(control.shape)


import matplotlib.pyplot as plt
 
edades = df.loc[df["Survived"] == 1, "Age"]
edades = edades.dropna()
plt.hist(edades, bins=range(0, 91, 10))
plt.xlabel("Edad en años")
plt.ylabel("Sobrevivientes")
plt.savefig(salida / "edades.png")
plt.show()




