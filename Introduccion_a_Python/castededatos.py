# variables tipo texto (str)

variable1 = "Texto"
variable2 = "12345"
variable3 = "texto12345"

# variables tipo numericas (int, float, complex)

variable4 = 10
variable5 = 2.5
variable6 = 1j

# al colocar en el print type, nos arroja en la consola que tipo de dato es

print(type(variable1))       #<class 'str'>
print(type(variable2))       #<class 'str'>
print(type(variable3))       #<class 'str'>
print(type(variable4))       #<class 'int'>
print(type(variable5))       #<class 'float'>
print(type(variable6))       #<class 'complex'>

# Casteo de str a int

variablecasteada = int(variable2)

print(type(variablecasteada))

# Casteo de int a str

variablecasteada2 = str(variable4)

print(type(variablecasteada2))

# Lista

lista = ["manzana", "pera", "naranja"]
x = list(("manzana", "pera", "naranja"))

# ¿Como se castea? (cambiar el tipo de dato) tipoDeDato ("el dato original")
# con type podemos saber que tipo de darto es el que estamos manejando
