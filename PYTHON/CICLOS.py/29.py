numero = int(input("Ingrese un número: "))

divisores = 0

for i in range(1, numero + 1):
    if numero % i == 0:
        divisores = divisores + 1

if numero > 1 and divisores == 2:
    print("El número es primo")
else:
    print("El número no es primo")
