# 12. Contar cuántas vocales tiene una cadena de texto ingresada por el usuario.
#Autor: Mateo Mosquera

texto = input("Ingrese un texto: ")

contador = 0

for letra in texto:

    if letra == "a" or letra == "e" or letra == "i" or letra == "o" or letra == "u":
        contador += 1

print("Vocales:", contador)