import pandas as pd 

datos = {
    "Ana":16 , "Luis":15 , "Eva": 17
}


notas = pd.Series(datos)
print(notas)

print(notas["Luis"])
print(notas.mean())

def resumen(datos):
    s = pd.Series(datos)
    return pd.Series({
        "Mínima": s.min(),
        "Máxima": s.max(),
        "Media": s.mean()
    })
 
print(resumen(datos))


df = pd.DataFrame({
    "Nombre": ["Ana", "Luis", "Eva"],
    "Nota": [16, 15, 17]
})
print(df.shape)
print(df[df["Nota"] >= 16])