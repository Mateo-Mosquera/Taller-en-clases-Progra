"""10. Juego de adivinar el número: la PC elige un random y tú debes adivinarlo con
pistas de "mayor/menor"."""
#Autor: Mateo Mosquera

import random

numero = random.randint(1,100)

while True:

    intento = int(input("Adivine el número: "))

    if intento < numero:
        print("El número es mayor")

    elif intento > numero:
        print("El número es menor")

    else:
        print("¡Ganaste!")
        break