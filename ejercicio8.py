# 8. Imprimir la tabla de multiplicar de un número dado.
#Autor: Mateo Mosquera

numero = int(input("Ingrese un número: "))

for i in range(1, 13):
    print(numero, "*", i, "=", numero * i)