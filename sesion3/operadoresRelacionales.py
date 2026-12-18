edad = 17

print("¿ Soy mayor de edad?", edad >= 18)
print("¿Soy menor de edad", edad < 18)
print("¿Tengo 17 años", edad == 17)
print("¿Tengo una edad diferente de 20?", edad != 20)

############# ¿TENGO SALDO SUFICIENTE EN YAPE?
saldo = int (input("Ingrese su saldo: "))
compra = int (input("Indique el monto de la compra:  "))

puedo_pagar = saldo >= compra
saldo_restante = saldo - compra

print ("¿Puedo pagarlo?", puedo_pagar)
print ("Saldo que quedaria S/" , saldo_restante)