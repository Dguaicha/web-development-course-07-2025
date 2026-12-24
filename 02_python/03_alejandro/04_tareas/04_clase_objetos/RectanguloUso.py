# Path: \02_python\01_instructor\02_intermedio\02_funciones\ProductoModular.py

# Con Rectangulo (lado, alto, perimetro, area)
from Rectangulo import Rectangulo

# from Archivo import Clase
 
if __name__ == "__main__":
    print('-------------- Main 2 Objeto Rectangulo 1 --------------')

    rectangulo1 = Rectangulo(1, 5, 3.5)
    rectangulo1.calcularArea()
    rectangulo1.calcularPerimetro()
    rectangulo1.mostrarResultados()

    print('-------------- Main 2 Objeto Rectangulo 2 --------------')

    rectangulo2 = Rectangulo(2, 7, 4.8)
    rectangulo2.calcularArea()
    rectangulo2.calcularPerimetro()
    rectangulo2.mostrarResultados()

    print('-------------- Main 2 Objeto Rectangulo 3 --------------')

    rectangulo3 = Rectangulo(3, 9, 7.9)
    rectangulo3.calcularArea()
    rectangulo3.calcularPerimetro()
    rectangulo3.mostrarResultados()

