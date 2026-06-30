"""6. FizzBuzz: Imprimir números del 1 al 100. Si es múltiplo de 3 imprime "Fizz",
si es de 5 "Buzz", y si es de ambos "FizzBuzz"."""
#Autor: Mateo Mosquera

for i in range(1, 101):

    if i % 3 == 0 and i % 5 == 0:
        print("FizzBuzz")

    elif i % 3 == 0:
        print("Fizz")

    elif i % 5 == 0:
        print("Buzz")

    else:
        print(i)