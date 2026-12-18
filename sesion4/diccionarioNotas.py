# notas = [[14, 16, 18], [12, 15, 18]]

# nombre = ["Ana", "Luis"]

grupo = {"Ana": [14, 16, 18], 
         "Luis": [12, 15, 18]}

grupo["Eva"] = [18, 18, 15]


for nombre , fila  in grupo.items():
    media = sum(fila) / len(fila)
    print("Estimado " , nombre , "Tu promedio de nota es " , media)

