numeros = []

cantidad = int(input("Cantidad de numeros: "))

for i in range(cantidad):
    numero = int(input("Ingrese un numero: "))
    numeros.append(numero)

print("Mayor:", max(numeros))
print("Menor:", min(numeros))
