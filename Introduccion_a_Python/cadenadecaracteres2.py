# Esto se llama Slicing, ponemos desde un indice hasta un indice NO INCLUIDO

txt = "seguimos trabajando con strings"
print(txt[:8]) # al no colocar nada al principio de las llaves y despues poner el 8, estamos marcadnole que tome los valores del inicio hasta el caracter numero 8
print(txt[23:]) # lo mismo que lo anterior, ahora mostrará desde el caracter 23 hasta el final del string
print(txt[0:9]) # aca le pedimos que imprima el string y le estamos limitando lo que queremos que muestre
# tambien se puden usar numeros negativos
print(txt[-7:]) # usando la logica de que contamos del final del string hacia atras

#-----------------------------------------------

# con lower podemos convertir textos en mayuscula a minuscula
txt2 = "LOS TEXTOS EN MAYUSCULA HACEN COMO SI ESTUVIERAS GRITANDO"
print(txt2.lower())
# tambien se puede hacer de esta manera
minusculas = txt2.lower()
print(minusculas)
# ahora pasaremos de minuscula a mayuscula
txt3 = "este texto es muy importante y nunca debe ir en misculas"
print(txt3.upper())
# tambien podemos usar la otra forma
mayusculas = txt3.upper()
print(mayusculas)

#-----------------------------------------------

# con strip podemos borrar los espacios en blanco que uno puede dejar accidentalmente

a = "                               ups dejé muchos espacios en blanco"
b = "contraseña     "

aCorregido = a.strip()
bCorregido = b.strip()

print(aCorregido)