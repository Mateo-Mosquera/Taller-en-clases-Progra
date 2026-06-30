# 14. Encontrar el número mayor y el menor en una lista sin usar max() ni min().
#Autor: Mateo Mosquera

lista = [1, 5, 2, 7, 22]

mayor = lista[0]
menor = lista[0]

for numero in lista:

    if numero > mayor:
        mayor = numero

    if numero < menor:
        menor = numero

print("Mayor:", mayor)
print("Menor:", menor)