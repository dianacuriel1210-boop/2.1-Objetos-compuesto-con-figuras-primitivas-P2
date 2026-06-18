from clases import *
from p5 import *
import copy

class Ventana:

    def __init__(self, escala=1.0):

        self.escala = escala
        self.figuras = []

        self.cuadrado_base = Cuadrado(
            2,
            "#000000",
            50,
            60,
            0,
            0,
            "#BE1FCC"
        )
        self.figuras.append(self.cuadrado_base)

        self.vidrio1 = Cuadrado(
            2,
            "#000000",
            15,
            15,
            5,
            5,
            "#45E30B"
        )
        self.figuras.append(self.vidrio1)

        self.vidrio2 = copy.deepcopy(self.vidrio1)
        self.vidrio2.posicion.coord_x = 30
        self.vidrio2.posicion.coord_y = 5
        self.figuras.append(self.vidrio2)

        self.vidrio3 = copy.deepcopy(self.vidrio1)
        self.vidrio3.posicion.coord_x = 5
        self.vidrio3.posicion.coord_y = 30
        self.figuras.append(self.vidrio3)

        self.vidrio4 = copy.deepcopy(self.vidrio1)
        self.vidrio4.posicion.coord_x = 30
        self.vidrio4.posicion.coord_y = 30
        self.figuras.append(self.vidrio4)

        self.base = Cuadrado(
            2,
            "#000000",
            50,
            10,
            0,
            50,
            "#007786"
        )
        self.figuras.append(self.base)

        for figura in self.figuras:
            figura.dimension.width *= self.escala
            figura.dimension.height *= self.escala
            figura.posicion.coord_x *= self.escala
            figura.posicion.coord_y *= self.escala

    def dibujar(self):
        for figura in self.figuras:
            figura.dibujar()