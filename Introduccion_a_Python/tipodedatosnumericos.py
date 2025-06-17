# Existen 3 tipos de datos numericos 
# 1 int    2.8 float 3j complex

x = 1  #int
y = 2.8 #float
z = 3j #complex

#print(type(x))
#print(type(y))
#print(type(z))

#casteo de int a float

a = 5
b = float(a)

print(b)
print(type(b))

#casteo de float a int

c = 34.3
d = int(c)

print(d)
print(type(d))

# no se puede realizar un casteo de un numero complex a un int o float

#-------------------------------------------

import random

f = random.randrange  (1,10)

print(f)

# otra forma de importar un numero de la biblioteca random es asi
import random

g = random.randint(1,9)
print(g)