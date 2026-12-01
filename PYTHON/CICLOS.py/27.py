numero = int(input("Ingrese un número: "))

suma = 0

for i in range(1, numero + 1, 2):
    suma = suma + i

print("La suma de los números impares es:", suma)
