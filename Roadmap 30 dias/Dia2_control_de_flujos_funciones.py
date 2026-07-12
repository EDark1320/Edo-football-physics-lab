def calcular_estadisticas(numeros):
    if not numeros:  # esto verifica que l lista no este vacia. 
        return None, None, None # regresa un tupla pero de nada o no regresa nada en este caso 

    # Calcular la Media o promedio:
    suma_total = 0 # comenzamos con la suma total pero desde el 0 para ir acumuando numeros 
    for num in numeros: # num es una variable temporal para ir iterando en la variante numeros
        suma_total += num # el += equivale a suma_total = suma_total + num y num toma el valor de cada numero uno por uno 
    media = suma_total / len(numeros) # len() cuenta el numero de elements 

    # Calculo de la mediana o valor central
    # Ordenamos la lista de menor a mayor usando la funcion nativa sorted()
    lista_ordenada = sorted(numeros)
    n = len(lista_ordenada) # n es una variable que almacena la cantidad de elementos

    if n % 2 != 0: # % es para devolver el residuo de una funcio, aqui se divide entre 2 y señala que debe ser distinto de 0
        # Si la cantidad de elementos es impar, tomamos el del centro
        mediana = lista_ordenada[n//2] # esto solo sirve si es impar pues si hay numero medio 
    else:
        # Si el par, promediamos los dos valores centrales
        mitad1 = lista_ordenada[(n//2)-1] # el numero impar de enmedio
        mitad2 = lista_ordenada[n//2] # numero par de enmedio 
        mediana = (mitad1 + mitad2)/2 # promedio de los medios

    # Calculamos la Moda o valor mas repetido
    # Usamos un diccionario para contar las frecuencias de cada número
    frecuencias = {} # los diccionarios contienen claves:valores, en este caso para guardar claves y valores se crea un diccionario vacio 
    for num in numeros: # iteramos en numeros bajo el nombre de num, num tomara el valor de cada elemento uno a uno  
        if num in  frecuencias: # si el numero YA EXISTE en el diccionario  
            frecuencias[num] += 1 # si ya existe lo guarda en el diccinario de nuevo sumando las veces que se encuentra 
        else: # si NO EXISTE 
            frecuencias[num] = 1 # si aun no existe lo guarda como un vaor nuevo 
    
    # Encontramos cual es la frecuencia maxima alcanzada 
    max_frecuencia = 0 # comiienza este contador desde 0 
    for frec in frecuencias.values(): # devuelve del diccionario la parte de valores de cada elemento 
        if frec > max_frecuencia: # si el contador es el mas grande de la lista de max_frecuencia 
            max_frecuencia = frec # entonces la max_frecuencia sera el valor de los elementos

    # Indentificamos que el numero o numeros tienen esa frecuencia maxima (por si hay bimodalidad)
    moda = []  # ahora si guardamos en una lista 
    for num, frec in frecuencias.items(): # en y con .items nos devuelve las claves y los valores del diccionario 
        if frec == max_frecuencia: # si frec es igual a max_frecuencia lo guardamos con ayuda de append en la lista ya existente o meor dicho sellecionamos ese valor 
            moda.append(num)

    # Retomamos los tres valores calculador como una tupla
    return media, mediana, moda

# Con esto muestra resultados:
mi_lista =[2, 3, 4, 5, 7, 23 ,6, 9 ,5]
media, mediana, moda = calcular_estadisticas(mi_lista)

print(f"lista de numeros: {mi_lista}")
print(f"lista_ordenada: {sorted(mi_lista)}")
print(f"media: {media}")
print(f"mediana: {mediana}")
print(f"moda: {moda}")

