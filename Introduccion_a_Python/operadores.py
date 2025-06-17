# Operadores : son un conjunto de simbolos que realizan una operacion especifica en uno o mas operados

# Tipos de operadores

# Aritmeticos
a = 6
b = 4
c = a+b    # + sumar
d = a-b    # - restar
e = a*b    # * multiplicar
f = a/b    # / para dividir
g = a//b   # // dividir entero (floor division)
h = a % b  # % resto o modulus en ingles
i = a ** b # ** exponenciacion
#-----------------------------------------------------------------------

# Comparacion
# no es lo mismo usar el = para asignar un valor a usar 2 = 
# == nos va a servir para comparar igualdades
# ! se usa para la negacion

dato1 = 5
dato2 = 4
print(dato1 != dato2) # no es igual
print(dato1 == dato2) # es igual
print(dato1 < dato2)  # menor que
print(dato1 > dato2)  # mayor que
print(dato1 <= dato2) # menor igual que
print(dato1 >= dato2) # mayor igual que

#-----------------------------------------------------------------------

# Logicos
# and (nos va a devolver true si y solo si ambas afirmaciones son verdaderas)
# or (nos va  adevolver true si alguna de las afirmaciones es verdadera)
# not (nos devolvera el opuesto al valor que siga, si era true nos da false y si era false nos da true)

p = 5
booleano = p > 3 and p < 10
print(booleano)

#--------------------------------------------------------------------------

# Asignacion
a1 = "Hola" # el igual es un operador de asignacion mas conocido
b1 = 123

c1 = 15
c1 = 23
print(c1) # python trabaja con sentencias por ende el ultimo valor que le cargamos a c1 es el que va a tomar  a la hora de imprimir
# ahora haremos uno de sumatoria
x = 10
sumatoria = 2
x += sumatoria
x += sumatoria
x += sumatoria

print(x) # si ponemos devuelta ese codigo se seguiria sumando el 2 al 12 y asi sucesivamente
# esto se puede realizar con +, -, *, /, //, % y **
#------------------------------------------------------------------------
# De pertenencia

texto = "Python, Django, R"

print("Django" in texto)
print("JavaScript" not in texto)

#-------------------------------------------------------------------------
# De identidad

# is
# is not

m = 34
n = 34

booleano1 = m is n
print(booleano1)

r = 10
s = 10
booleano2 = r is not s
print(booleano2)
#-------------------------------------------------------------------------