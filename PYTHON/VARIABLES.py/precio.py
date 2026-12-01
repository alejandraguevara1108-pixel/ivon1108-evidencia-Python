#Precio

precio = float(input("Precio:$ "))
descuento = float(input("Descuento aplicado:$ "))

valor_descuento = precio * descuento / 100
precio_final = precio * valor_descuento

print("Precio original:$ ", precio)
print("Descvuento aplicado:$ ", valor_descuento)
print("Precio final:$ ", precio_final)
