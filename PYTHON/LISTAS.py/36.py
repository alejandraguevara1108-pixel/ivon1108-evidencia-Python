numeros = []
sin_repetidos = []

cantidad = int(input("Cantidad de numeros: "))

for i in range(cantidad):
    numero = int(input("Ingrese un numero: "))
    numeros.append(numero)

for numero in numeros:
    if numero not in sin_repetidos:
        sin_repetidos.append(numero)

print("Lista sin elementos repetidos:")

for numero in sin_repetidos:
    print(numero)
