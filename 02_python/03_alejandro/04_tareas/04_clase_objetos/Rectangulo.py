# Path: 
    # 02_python\01_instructor\03_avanzado\01_clase_simple\Producto.py
    # 02_python\01_instructor\03_avanzado\01_clase_simple\ProductoUso.py

# Con Rectangulo (lado, alto, perimetro, area)

class Rectangulo:

    id = 0
    longitud = 0
    altura  = 0
    area = 0.0
    perimetro = 0.0

    def __init__(self,id,longitud,altura):
        self.id = id
        self.longitud = longitud
        self.altura = altura
        self.area = 0.0
        self.perimetro = 0.0

    def calcularArea(self):
        self.area = self.longitud * self.altura

    def calcularPerimetro(self):
        self.perimetro = 2 * (self.longitud + self.altura)

    def mostrarResultados(self):
        print('Rectangulo ',self.id,self.longitud,self.altura,self.area,self.perimetro)