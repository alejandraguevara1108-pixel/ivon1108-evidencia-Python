calificaciones = []

cantidad = int(input("Cantidad de calificaciones: "))

for i in range(cantidad):
    nota = float(input("Ingrese una calificacion: "))
    calificaciones.append(nota)

promedio = sum(calificaciones) / cantidad

print("Promedio:", round(promedio, 2))
