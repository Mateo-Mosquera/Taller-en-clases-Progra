#11. Crear el juego de Piedra, Papel o Tijera contra la computadora.
#Autor: Mateo Mosquera

jugador1 = input("Jugador 1: ")
print("\n" * 30)
jugador2 = input("Jugador 2: ")

if jugador1 == jugador2:
    print("Empate")

elif jugador1 == "piedra" and jugador2 == "tijera":
    print("Gana jugador 1")

elif jugador1 == "papel" and jugador2 == "piedra":
    print("Gana jugador 1")

elif jugador1 == "tijera" and jugador2 == "papel":
    print("Gana jugador 1")

else:
    print("Gana jugador 2")