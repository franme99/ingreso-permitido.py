  #// paso 1: Solicitar entrada al usuario
  #mostrar mensaje: "Por favor, ingrese una palabra"
  #definir variable palabra_ingresada con la lectura de la entrada

  #// paso 2: contar la cantidad de letras
  #cantidad_letras = longitud de palabra_ingresada

  #// paso 3: mostrar al usuario el resultado
  #mostrar mensaje: "la palabra ingresada tiene", cantidad_letras, "letras"

palabra_ingresada = input ("Por favor ingrese la palabra:")

cantidad_letras = len(palabra_ingresada)

print("La palabra ingresada tiene", cantidad_letras, "letras.")
