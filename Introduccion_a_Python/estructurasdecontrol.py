# Estructuras de control, condicionales
# IF, ELIF, ELSE

f = 7

if f > 7:
    print("Aprobado")
elif f < 7:
    print("Desaprobado")
else:
    print("f es igual a 7")

#---------------------------------------
# Quisieramos viajar internacionalmente
visa = True
pasaporte = True

if visa and pasaporte:
    print("Puedes ingresar al pais de destino")
elif pasaporte and not visa:
    print("Puedes ingresar solo a los paises que no necesitan visa")
else:
    print("Debes conseguir la documentacion antes de viajar")

#-----------------------------------------
# Entrar a un boliche

edad = 18

if edad < 18 or edad > 80:
    print("No puedes ingresar al boliche por una cuestion de seguridad")
elif edad >= 18 and edad <= 80:
    print("Puedes ingresar al boliche")

#-------------------------------------------------

# Estructura de control: manejo de errores
# try, except, finally

# manejo de la division por cero

a = 10
b = 0
try: #intenta hacer algo
    resultado = a/b
    print(resultado)
except ZeroDivisionError: # si tiene un error lo maneja
    print("no se puede dividir por cero")
finally: #
    resultado = 0

print(resultado)

#-----------------------------------------------------

# palabras clave dentro de las estructuras de control

#break
# aca le damos el valor dos a la variante num y usamos el break para que corte con el contador
num = 2
while num < 10:
    print(num)
    if num == 5:
        break
    num += 1
# continue

for f in range(1,10):
    if f % 2 == 1:
        continue
    print(f)

# pass

edadd = 19
if edadd > 18:
   print("podes pasar")
elif edadd == 18:
    pass
else:
    print("no puedes pasar.")