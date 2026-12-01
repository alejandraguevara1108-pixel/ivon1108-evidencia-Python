#converciones

segundos = int(input("Segundos: "))

horas = segundos // 3600
restos = segundos % 3600
minutos = restos // 60
segundos_final = restos % 60

print(horas, "hora(s)")
print(minutos, "minuto(s)")
print(segundos_final, "segundo(s)")
