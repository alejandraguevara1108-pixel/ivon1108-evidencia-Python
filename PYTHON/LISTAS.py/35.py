palabras = []

cantidad = int(input("Cantidad de palabras: "))

for i in range(cantidad):
    palabra = input("Ingrese una palabra: ")
    palabras.append(palabra)

print("Lista invertida:")

for palabra in palabras[::-1]:
    print(palabra)
