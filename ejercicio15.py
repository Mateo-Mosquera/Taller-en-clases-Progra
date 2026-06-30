#15. Eliminar los elementos duplicados de una lista.
#Autor: Mateo Mosquera
lista = [1, 2, 2, 3, 4, 4, 5]

nueva = []

for numero in lista:

    if numero not in nueva:
        nueva.append(numero)

print(nueva)