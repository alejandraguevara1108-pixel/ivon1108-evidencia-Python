lista1 = []
lista2 = []

cantidad = int(input("Cantidad de elementos: "))

print("Lista 1:")

for i in range(cantidad):
    numero = int(input("Ingrese un numero: "))
    lista1.append(numero)

print("Lista 2:")

for i in range(cantidad):
    numero = int(input("Ingrese un numero: "))
    lista2.append(numero)

lista3 = lista1 + lista2

print("Lista combinada:")

for numero in lista3:
    print(numero)
