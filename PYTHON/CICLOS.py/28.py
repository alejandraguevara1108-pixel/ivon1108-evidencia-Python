palabra = input("Ingrese una palabra: ")

contador = 0

palabra = palabra.lower()

for letra in palabra:
    if letra in "aeiouáéíóú":
        contador = contador + 1

print("La palabra contiene", contador, "vocales")
