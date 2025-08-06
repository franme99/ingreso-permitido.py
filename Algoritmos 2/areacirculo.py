#1er paso: solicitar al usuario que ingrese el radio del circulo

import math


radio = float(input("Por favor, ingresar el radio del circulo: "))

#2do paso: calcular el area del circulo utilizando la formula area = π * radio ^[2]

area = math.pi * (radio**2)

#3er paso: mostrar el area calculada

print("El area del circulo con radio", radio, "es: ", area)

#------------------------------------------------------------
