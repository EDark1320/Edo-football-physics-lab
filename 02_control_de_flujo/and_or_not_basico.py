# a veces una condicion no es suficiente
# and: ambas condiciones son deben ser verdaderas

print("and:\n")
edad = 24
lesionado = False
if edad < 35 and lesionado == False:
    print("Puede jugar")

# Basta con que una condicion sea verdaderas

print("\nor")
goles = 24
asistencias = 6
if goles > 20 or asistencias > 15: 
    print("jugador destacado")


# invierte el valor logico:
print("\nnot")

lesionado = False
if not lesionado:
    print("Disponible")
