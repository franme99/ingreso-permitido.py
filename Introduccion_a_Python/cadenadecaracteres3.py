# vamos a ver ahora como concatenar
a = "Hola"
b = "mundo"
c = a + " " + b

print(c)

# ahora haremos un texto string donde lo concatenaremos con un int
txt = "Este curso dura un aproximado de: {1} horas y tendrá {0} clases" #aclaramops el orden de los datos que va a imprimir la consola

horas = 10
clases = 65
print (txt.format(clases, horas))
#-------------------------------------
# con la barra espaciadora invertida \ (ALTGR + ') nos da la posibilidad de usar comillas dobles dentro de un string con comillas dobles

j = "La mejor serie del mundo es \"Breaking Bad\""
print(j)

# tambien el \n nos sirve para darle un salto de parrafo al texto

h = "La mejor serie que vi en mi vida es:\nBreaking  Bad"
print(h)
