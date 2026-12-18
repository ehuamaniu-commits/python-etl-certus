notas = [[14, 16, 18], [12, 15, 18]]

nombre = ["Ana", "Luis"]

index = 0
for fila in notas:

    total = sum(fila)
    promedio = total / len(fila)
  
    print ("El estudiante llamado ", nombre[index] ,
            "Tiene una sumatoria de nota " , total , "y tiene un promedio de " , promedio)
    index = index + 1
