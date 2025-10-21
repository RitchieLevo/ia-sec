#Juego de adivinanza de números

import random #sirve para generar números aleatorios
import time #sirve para manejar tiempos

# variable para crear un número aleatorio entre 1 y 10
numero_aleatorio = random.randint(1, 10)

intentos = 0 #contador de intentos
print("¡Bienvenido al juego de adivinanza de números!")
time.sleep(1) #pausa de 1 segundo
print("Estoy pensando en un número entre 1 y 10.")
time.sleep(1) #pausa de 1 segundo

