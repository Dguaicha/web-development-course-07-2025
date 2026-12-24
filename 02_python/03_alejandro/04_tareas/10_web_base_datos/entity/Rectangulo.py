# Path: \02_python\01_instructor\03_avanzado\06_web\05_forms
#Lo mismo pero con Rectangulo (lado, alto, perimetro, area)

# Con Rectangulo (lado, alto, perimetro, area)

class Rectangulo:
    
    lado = 0
    alto = 0
    perimetro = 0
    area = 0

    def __init__(self, lado, alto, perimetro, area):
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
        print(f"Perimetro = {self.perimetro}, Area = {self.area}")

    def __str__(self):
        return f"Rectangulo: {self.lado} x {self.alto}, Perimetro: {self.perimetro}, Area: {self.area}"