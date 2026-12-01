numeros = []

cantidad = int(input("Cantidad de numeros: "))

for i in range(cantidad):
    numero = int(input("Ingrese un numero: "))
    numeros.append(numero)

buscar = int(input("Numero a buscar: "))

if buscar in numeros:
    posicion = numeros.index(buscar)
    print("El numero", buscar, "se encuentra en la posicion:", posicion)
else:
    print("El numero no se encuentra en la lista")
