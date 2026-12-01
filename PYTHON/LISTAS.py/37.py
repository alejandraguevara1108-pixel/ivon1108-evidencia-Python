numeros = []

cantidad = int(input("Cantidad de numeros: "))

for i in range(cantidad):
    numero = int(input("Ingrese un numero: "))
    numeros.append(numero)

for i in range(cantidad):
    for j in range(i + 1, cantidad):
        if numeros[i] > numeros[j]:
            temporal = numeros[i]
            numeros[i] = numeros[j]
            numeros[j] = temporal

print("Lista ordenada:")

for numero in numeros:
    print(numero)
