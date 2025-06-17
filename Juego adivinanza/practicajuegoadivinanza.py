import random


numero_secret = random.randint(1,101)
adivinado = False

print("Bienvenido al juego, donde deberas adivinar el numero secreto")

while not adivinado:
    entrada = input("Coloca un numero del 1 al 100:  ") # TODO: convertir a numero
    numero = int(entrada)
    if numero == numero_secret:
        print("Felicitaciones adivinaste el numero secreto")
        adivinado = True
    elif numero < numero_secret:
         print("el numero es mayor al ingresado")
    else:
        print("el numero es menor al ingresado")

