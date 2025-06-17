#Tipos de datos 

# Texto
# str (cadena de caracteres) string
from operator import truediv


texto = "Cadena de caracteres"

#-----------------------------------
# Numerico

# int (emtero)
numero_entero = 10

# float (flotante)
numero_flotante = 3.14

# complex (complejo)
numero_complejo = 2 + 4

#-----------------------------------

# Secuencia

# list (lista) ordenada y mutable (se puede cambiar)
lista = [1,2,3,4]

# tuple (tupla) colecciones ordenada e inmutable
tupla = [1,2,3,4]

# range (rango) secuencia inmutable de numeros
rango = range(0, 10)

#-----------------------------------

# Mapping type (mapeo)

# dict (diccionario) coleccion no ordenada de pares clave-valor
diccionario = {"nombre" = "franco"
    "edad" = 24
    "direccion" = "miguel cane 1955"}

#------------------------------------

# Set types (conjunto)
# set (conjunto) coleccion no ordenada y mutable de elementos UNICOS (no permite repetir)

conjunto = {1,2,3,4}

# frozenset (conjunto inmutable)
conjunto_inmutable = frozenset ({1,2,3,4})

# boolean (puede ser verdadero o falso)
booleano =  True
booleano2 = False

#---------------------------------------

# Binary types (binario)

# bytes (representa una secuencia inmutable de bytes)
bytes_data = b"datos"

#bytearray (array de bytes) una secuencia mutable de bytes
bytearray_data = bytearray(b"datos")

# memoryview (vista de memoria) permite accedere a la memoria de objetos de bytes sin hacer una copia
memoria = memoryview(b"datos")

#-----------------------------------------

# None / null (nulo)

# nonetype (nulo) representa la ausencia de valor o la no definicion
nulo = None



