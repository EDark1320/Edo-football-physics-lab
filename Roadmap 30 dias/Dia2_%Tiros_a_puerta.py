# Programa que calcula porcentaje de tiros a puerta 

tiro_totales = int(input("Ingrese el total de tiros: "))
tiro_puerta = int(input("Ingrese el total de tiros a puerta: "))   

porcentaje = tiro_puerta / tiro_totales * 100

if porcentaje >= 60:
	resultado = "Excelente puntería"
elif porcentaje >= 40:
	resultado = "Buena puntería"
elif porcentaje >= 20:
	resultado = "Puntería promedio"
else:
	resultado = "Mala puntería"

print(f"Porcentaje de tiros a puerta: {porcentaje:.2f}%")
print(f"Resultado: {resultado}")

