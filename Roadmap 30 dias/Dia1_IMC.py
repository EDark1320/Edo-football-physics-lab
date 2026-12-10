def calcular_imc(peso,altura):
    # Calcular el IMC
    return peso/altura**2

def interpretar_imc(imc):
    # Interpretar el valor de IMC segun la OMS:60
    if imc < 18.5:
        return "Bajo peso","\033[93m" #Amarillo
    elif 18.5 <= imc < 25:
        return "Peso Normal","\033[92m" #Verde
    elif 25 <= imc < 30:
        return "Sobrepeso","\033[93m" #Amarillo
    elif 30 <=imc < 35:
        return "Obesidad grado 1","\033[91m" #Rojo
    elif 35 <= imc < 40:
        return "Obesidad grado 2","\033[91m" #Rojo
    else:
        return "Obesidad grado 3","\033[91m" #Rojo


def mostrar_tabla_referencia():
    print("\n"+"="*40)
    print(" TABLA DE REFERENCIA IMC (OMS)")
    print("="*40)
    print("Menos de 18.5 -> Bajo peso")
    print("18.5 - 24.9 -> Peso normal")
    print("25.0 - 29.9 -> Sobrepeso")
    print("30.0 - 34.5 -> Obesidad grado 1")
    print("35.0 - 39.9 -> Obesidad grado 2")
    print("40 o más -> Obesidad grado 3")
    print("="*40+"\n")

def main():  #logica pincipal, se encarga de orquestar paso a paso la calculadora de IMC
    print("="*40+"\n")
    print(" CALCULDORA DE IMC")
    print("="*40+"\n")

    mostrar_tabla_referencia()

    while True: #encierra la solicitud de datos y vlidacion para reintentar
        try:         # el try debe estar identado porque es lo que engloba al codigo despues de las definiciones
            # Solicitar datos al usuario
            peso = float(input("Ingresa tu peso: "))
            altura = float(input("Ingresa tu altua: "))

            # Validad datos del usuario
            if peso <=0 or altura <= 0: # todos estos if se encargan de que funcio y no se corte el programa en un error
                print("\nError : El peso y la altura deben ser números positivos")
                continue #vuelve al inicio del bucle

            if altura >= 3 or altura < 0.3:
                print("\n¿Seguro que la estatura es correcta? (Rango esperado: 0.3m - 3m)")
                continue
            #si llegamos aqui, los datos de validacion, salimos del bucle
            break

        except ValueError:
            print("\nError: Por favor ingresa valores numéricos válidos.")
            print("Por favor, intenta de nuevo.\n")
        except KeyboardInterrupt:
            print("\n\n ¡Hasta luego!!")
            return  # Salir completamente del programa

    #Calcular IMC
    imc = calcular_imc(peso,altura)
    categoria, color = interpretar_imc(imc) #se crea la categoria y color para integrpretar segun los dats que tenemos en funcion de la definicion


    #Mostrar resultados
    print("\n"+"="*40)
    print("RESULTADOS")
    print("="*40)
    print(f"Peso: {peso:.2f} kg") #imprime lo que el usuario dio
    print(f"Altura: {altura:.2f} m")
    print(f"{color}IMC: {imc:.2f} kg/m2\033[0m") #mostramos que ya los resultaos y su categria
    print(f"{color}Categria: {categoria}\033[0m")

    # REcomendacio personalizada
    #  print("\n" + "-"*40)
    #if imc < 1

if __name__ == "__main__":
    main()
