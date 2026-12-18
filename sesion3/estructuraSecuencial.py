nota1 =5
nota2 = 18
nota3 = 5

promedio = (nota1 + nota2 + nota3)/3

print("Mi promedio" , promedio)

if promedio >=13:
    print("Felicidades has aprobado")
else:
    print("Has desaprobado")

#### SEMAFORO

color = input("Ingrese color del semaforo: ")

if color == "rojo":
    print("Detenerse")
elif color == "amarillo":
    print("Precaución")
elif color == "verde":
    print("Avanzar")
else:                             
    print("Color incorrecto")
