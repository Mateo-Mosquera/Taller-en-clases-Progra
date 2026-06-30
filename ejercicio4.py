# 4. Calcular el IMC (Índice de Masa Corporal) a partir de peso y altura.
#Autor: Mateo Mosquera

peso = float(input("Ingrese su peso en kilogramos: "))
altura = float(input("ingrese su altura en metros: "))

imc = peso / (altura * altura)

print("su imc es: ", imc)