print("¡Hola jugador 1! ¿Cuál es tu nombre?: ") # Se le pide al jugador 1 que ingrese su nombre 
nombre1 = input() # Se guarda el nombre del jugador 1 en la variable nombre1
print("¡Hola jugador 2! ¿Cuál es tu nombre?: ") # Se le pide al jugador 2 que ingrese su nombre y se guarda en la variable nombre2
nombre2 = input() # Se guarda el nombre del jugador 2 en la variable nombre2

nombre1 = nombre1.lower() # Se pasa a minuscula el nombre del jugador 1 
nombre2 = nombre2.lower() # Se pasa a minuscula el nombre del jugador 2

#Vamos a hcaer 3 turnos y de ahi sacaremos un ganador.
#Si el jugador 1 gana el turno se le asigna un punto, lo mismo para el jugador 2, y si es empate no se asigna ningun punto, al final de los 3 turnos se comparan los puntos y se saca un ganador, si ambos jugadores tienen la misma cantidad de puntos se declara un empate

puntos_jugador1 = 0
puntos_jugador2 = 0
turnos = 0


while turnos <3:

    jugador1 = input("!Hola: " + nombre1 + "!" + " ¿Que eliges? ¿piedra, papel o tijeras?: ") # Se le pide al jugador 1 que elija entre piedra, papel o tijeras y se guarda su elección en la variable jugador1
    jugador2 = input("!Hola: " + nombre2 + "!" + " ¿Que eliges? ¿piedra, papel o tijeras?: ") # Se le pide al jugador 2 que elija entre piedra, papel o tijeras y se guarda su elección en la variable jugador2

    jugador1 = jugador1.lower().strip()#Se pasa a minuscula la elección del jugador 1 y se quitan posibles espacios al inicio o al final de la cadena
    jugador2 = jugador2.lower().strip()#Se pasa a minuscula la elección del jugador 2 y se quitan posibles espacios al inicio o al final de la cadena

    print("Jugador1:", jugador1)
    print("Jugador2:", jugador2)
    
    condicion1 = jugador1 == "piedra" and jugador2 in ["tijera","tijeras"]
    condicion2 = jugador1 == "papel" and jugador2 == "piedra"
    condicion3 = jugador1 in ["tijera","tijeras"] and jugador2 == "papel"

    if jugador1 == jugador2: #Recordemos que la variable contiene lo que escribio la persona (tanto pieda, como papel como tijera)
        print("¡Empate!")
        turnos +=1
    elif condicion1 or condicion2 or condicion3:
        print("Gana jugador 1!")
        turnos +=1
        puntos_jugador1 += 1
    else:
        print("Gana jugador 2!")
        turnos +=1
        puntos_jugador2 += 1   
      

if puntos_jugador1 > puntos_jugador2:
    print("¡Felicidades " + nombre1 + " has ganado el juego con " + str(puntos_jugador1) + " puntos!")
elif puntos_jugador2 > puntos_jugador1: 
    print("¡Felicidades " + nombre2 + " has ganado el juego con " + str(puntos_jugador2) + " puntos!")
else:    
    print("¡El juego ha terminado en empate con " + str(puntos_jugador1) + " puntos para ambos jugadores!")


