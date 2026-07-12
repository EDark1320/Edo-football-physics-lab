# Supongamos que tienes medicines con algunos errores (numeros negativos):
mediciones = [1.2, -0.5, 3.4, -1.1, 2.8]

# 1.- Creas una lista vacia para guardar solo los datos que sirven.
datos_limpios = []
datos_sucios = []
# 2.- Recorres los datos originales 
for valor in mediciones:
    if valor > 0: # Si el dato es valido
    # 3.- Lo vas guardando en tu nueva lista, uno por uno
        datos_limpios.append(valor)

for basura in mediciones:
    if basura < 0:
        datos_sucios.append(basura)

print(datos_limpios)
print(datos_sucios)
