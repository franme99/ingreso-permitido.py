# para escribir texto utilizamos las comillas simples ''

txt1 = 'Hola mundo 1'

# tambien podemos hacer lo mismo con las comillas dobles ""

txt2 = "Hola mundo 2"

# y si utilizamos las comillas triples dobles """ """ se va a generar un salto de linea en la consola

txt3 = """
Hola mundo 3
"""

print(txt1)
print(txt2)
print(txt3)

# tambien podemos imprimir solo una parte del texto siempre considerando el orden 01233

print(txt3[4])

# podemos usar la funcion len para contar la cantidad de caracteres que tiene una palabra

int = len(txt3)
print(int)

# tambien podemos pedirle a python que nos diga si una palabra se encuentra en el texto

a = "Hola que tal? mi nombre es Franco Medina."
print("Franco"in a) # estas busquedas son case sensitive osea importan las mayusculas y los acentos

# tambien podemos usar el contexto de no

b = "Hola como estan? ornitorrinco"
print("ornitorrincos" not in b)