numeros = []

cantidad = int(input("Cantidad de numeros: "))

for i in range(cantidad):
    numero = int(input("Ingrese un numero: "))
    numeros.append(numero)

mayor = max(numeros)
segundo = None

for numero in numeros:
    if numero < mayor:
        if segundo == None or numero > segundo:
            segundo = numero

if segundo == None:
    print("No existe un segundo numero mayor")
else:
    print("El segundo numero mayor es:", segundo)
