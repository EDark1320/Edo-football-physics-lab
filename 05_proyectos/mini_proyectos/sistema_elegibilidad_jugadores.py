#Pide al usuario:
edad = int(input("Edad del jugador: "))
lesionado = input("Esta lesionado? (si/no): ").lower()
min_jugados_semana = int(input("minutos jugados por el jugador esta semana: "))

if lesionado == "si":
    print("No puede jugar")
elif edad > 40:
    print("Que ya mejor se retire!")
elif min_jugados_semana > 300:
    print("Necesita descanso")
else:
    print("Puede jugar")
