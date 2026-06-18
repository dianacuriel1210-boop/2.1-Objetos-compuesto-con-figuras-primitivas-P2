from p5 import *
from models import Ventana

MAX_WIDTH = 800
MAX_HEIGHT = 700

ventana = None

def setup():
    global ventana

    size(MAX_WIDTH, MAX_HEIGHT)

    ventana = Ventana(1.0) #cambiar escala aqui

def draw():
    background(220)
    ventana.dibujar()

run()