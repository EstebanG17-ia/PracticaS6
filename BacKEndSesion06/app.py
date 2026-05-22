from p5 import *
from classes.clases import *

cuadrado = None
cuadrado2 = None

def setup():
    global cuadrado, cuadrado2
    size(600, 600)
    # Inicializamos los cuadrados pasándole velocidades distintas al final (vel_x, vel_y)
    cuadrado = Cuadrado(2, "#000000", 50, 50, 10, 10, "#FFFFFF", vel_x=4, vel_y=3)
    cuadrado2 = Cuadrado(2, "#000000", 60, 60, 100, 300, "#FF0000", vel_x=-3, vel_y=5)

def draw():
    # Limpiamos el fondo con un color gris claro para que no se arrastren los dibujos anteriores
    background(240)
    
    # Cuadrado 1: Mover y dibujar
    cuadrado.desplazar_rebotar()
    cuadrado.dibujar()
    
    # Cuadrado 2: Mover y dibujar
    cuadrado2.desplazar_rebotar()
    cuadrado2.dibujar()

run()