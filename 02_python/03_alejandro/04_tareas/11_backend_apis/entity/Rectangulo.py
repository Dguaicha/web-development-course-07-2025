# Solo con Rectangulo (lado, alto, perimetro, area)
# Add funcion transformarJson

import json

class Rectangulo:
    
    id = 0
    lado = 0
    alto = 0
    perimetro = 0
    area = 0

    def __init__(self, id, lado, alto, perimetro, area):
        self.id = id
        self.lado = lado
        self.alto = alto
        self.perimetro = perimetro
        self.area = area

    def calcularPerimetro(self):
        self.perimetro = 2 * (self.lado + self.alto)
        return self.perimetro

    def calcularArea(self):
        self.area = self.lado * self.alto
        return self.area

    def mostrarTotales(self):
        print('Rectangulo ',self.id,self.area,self.perimetro)
    
    def __str__(self):
        return f"{self.id}. {self.area} = {self.perimetro}"
    

    def convertirJson(self):
        # json.dumps(

        return {
            'id' : self.id,
            'lado' : self.lado,
            'alto' : self.alto,
            'perimetro' : self.perimetro,
            'area' : self.area
        }
