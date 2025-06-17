# while (mientras x se cumpla una condicion)

contador = 0

while contador < 5:
    print("El contador es: ", contador)
    contador += 1 #colocamos +=1 para que no haga un loop infinito y cuente hasta 5
# otro ejemplo

contador1 = 0
limite = 5
sumatoria = 0

while contador1 <= limite:
    sumatoria += contador1
    contador1 += 1

print("La suma de los numeros hasta:", limite, "es:", sumatoria)

# Bucle for

for f in range(4):
    print(f)

for f in range(2,20,2): # el ultimo 2 es para que salte de 2 en 2 y el 20 no se cuenta 
    print(f)

for g in range(50):
    if g == 37:
        print("Paso por el numero 37")

#-------------------------------------------------------------------------------
# manejo de errores (try, except y finally)

# manejo de la division por cero
a = 10
b = 0
#c = a/b
#print(c)

try:
    resultado = a/b
    print(resultado)
except ZeroDivisionError:
    print("No se puede dividir por cero")

print("Hola amiguito este mensaje quiero que salga a pesar de los errores")    