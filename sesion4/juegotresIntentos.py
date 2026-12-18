import random
secreto = random.randint(1, 10)
intentos = []
for turno in range(3):
    n = int(input("Tu número: "))
    intentos.append(n)
    if n == secreto:
        print("¡Acertaste!")
        break
print(intentos)