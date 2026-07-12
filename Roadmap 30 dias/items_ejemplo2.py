datos = [1, -2, 3.2, 5, -2.4, -9, 0]

datos_limpios = []
datos_sucios = []

for numeros in datos:
    if numeros > 0:
        datos_limpios.append(numeros)
    elif numeros < 0:
        datos_sucios.append(numeros)

print(datos_limpios)
print(datos_sucios)
