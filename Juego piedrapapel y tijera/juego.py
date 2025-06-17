jugador1 = input("Hola, ¿que eliges? ¿piedra, papel o tijera?  ")
jugador2 = input("Hola, ¿que eliges? ¿piedra, papel o tijera?  ")

if jugador1 == jugador2:
    print("EMPATE")
elif (jugador1 == "piedra" and jugador2 == "tijeras") or (jugador1 == "papel" and jugador2 == "piedra") or (jugador1 == "tijeras" and jugador2 == "papel"):
    print ("HA GANADO EL JUGADOR 1")
else:
    print("HA GANADO EL JUGADOR 2")
