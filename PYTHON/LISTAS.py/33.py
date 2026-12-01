numeros = []
pares = 0
impares = 0

cantidad = int(input("Cantidad de numeros: "))

for i in range(cantidad):
    numero = int(input("Ingrese un numero: "))
    numeros.append(numero)

    if numero % 2 == 0:
        pares = pares + 1
    else:
        impares = impares + 1

print("Pares:", pares)
print("Impares:", impares)
