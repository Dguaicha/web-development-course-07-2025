# Con Rectangulo (lado, alto, perimetro, area)

class Rectangulo:
    
    def __init__(self, lado, alto):
        self.lado = lado
        self.alto = alto
        self.perimetro = 2 * (lado + alto)
        self.area = lado * alto

    def calcularPerimetro(self):
        return self.perimetro
    
    def calcularArea(self):
        return self.area
    
    def mostrarTotales(self):
        print(f"Perimetro = {self.perimetro}, Area = {self.area}")

    def __str__(self):
        return f"Rectangulo: {self.lado} x {self.alto}, Perimetro: {self.perimetro}, Area: {self.area}"