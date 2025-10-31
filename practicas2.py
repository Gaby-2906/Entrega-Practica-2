# Programa: La Trifecta

import math  # para usar la función factorial

while True:
    # Paso 1: pedir un número entero para iniciar
    numero = input("Ingrese un número entero para iniciar (0 o no entero para salir): ")

    # Verificar que sea un número entero
    if not numero.isdigit():
        print("No ingresó un número entero. Fin del programa.")
        break

    numero = int(numero)

    if numero == 0:
        print("Ingresó 0. Fin del programa.")
        break

    # Paso 2: pedir una palabra o frase
    texto = input("Ingrese una palabra o frase: ")

    # Contar los caracteres (incluyendo espacios)
    cantidad = len(texto)
    print(f"La cantidad de caracteres es: {cantidad}")

    # Paso 3: calcular factorial del número de caracteres
    factorial = math.factorial(cantidad)
    print(f"El factorial de {cantidad} es: {factorial}")

    # Paso 4: determinar si el factorial es par o impar
    if factorial % 2 == 0:
        print("El resultado es PAR.")
    else:
        print("El resultado es IMPAR.")

    # Paso 5: volver al inicio
    print("\n----- Reiniciando el programa -----\n")