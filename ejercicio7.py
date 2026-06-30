#7. Verificar si un número es primo.
#Autor: Mateo Mosquera

numero = int(input("Ingrese un número: "))
divisor = 1
contador = 0

while divisor <= numero:
    if numero % divisor == 0:
        contador += 1 
    divisor += 1
if contador == 2:
    print("El número es primo")
else:
    print("El número NO es primo")