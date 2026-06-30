# 9. Sumar los dígitos de un número entero (ej. 123 → 1+2+3 = 6).

#Autor: Mateo Mosquera


numero = input("Ingrese un número: ")

digitos = []

for i in numero:
    digitos.append(int(i))

suma = 0

for i in digitos:
    suma = suma + i

print("La suma es:", suma)