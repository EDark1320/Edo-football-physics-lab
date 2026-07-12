n = 1 # iniciamos el contador en 1
while n <= 50: # condiciona mientras nu supere de 100
    if n % 3 == 0:
        print("multiplo de 3")
    elif n % 5 == 0: 
        print("multiplo de 5")
    elif n % 3 == 0 and n % 5 == 0:
        print("multiplo de 3 y 5")
    else:
        print(n)
    n += 1 # actualizamos el contado, asi como a sobre pasa de 100 entonces ya se cierra el bucle 
