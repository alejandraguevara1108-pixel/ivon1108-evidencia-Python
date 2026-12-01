#temperatura

temperatura_celsius = float(input("Ingrese la temperatura en Celsius: "))
temperatura_fahrenheit = float(input("Ingrese la temperatura en Fahrenheit: "))
temperatura_kelvin = float(input("Ingrese la temperatura en Kelvin: "))

temperatura_fahrenheit = (temperatura_celsius * 9/5) +32
temperatura_kelvin = temperatura_celsius + 273.15

print("Celsius" ,temperatura_celsius, "C°")
print("Fahrenheit" ,temperatura_fahrenheit, "F")
print("Kelvin" ,temperatura_kelvin, "K")
