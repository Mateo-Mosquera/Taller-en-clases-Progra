#17. Encontrar los elementos comunes (intersección) entre dos listas.
#Autor: Mateo Mosquera

lista1 = [1, 2, 3, 4]
lista2 = [3, 4, 5, 6]

comunes = []

for numero in lista1:

    if numero in lista2:
        comunes.append(numero)

print(comunes)