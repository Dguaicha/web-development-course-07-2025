# Path: \02_python\01_instructor\03_avanzado\02_db\01_facturacion\04_proyecto\*
#           data\RectanguloData.py
#           entity\Rectangulo.py
#           Principal.py

# Base_Datos: geometria
# Tabla DB:   rectangulo

from data.RectanguloData import RectanguloData
from entity.Rectangulo import Rectangulo

# Con Rectangulo (lado, alto, perimetro, area)

if __name__ == "__main__":

    rectangulo_data = RectanguloData()

    
    print('------------------ INGRESAR DATOS ------------------')

    nuevo_rectangulo = Rectangulo(5, 10)
    rectangulo_data.guardarRectangulo(nuevo_rectangulo)

    print('------------------ SELECCIONAR DATOS ------------------')

    rectangulos = rectangulo_data.obtenerRectangulos()
    for r in rectangulos:
        print(r)

    print('------------------ SELECCIONAR DATO ------------------')

    rectangulo2 = rectangulo_data.seleccionarRectangulo(1)
    print(rectangulo2)

    print('------------------ ACTUALIZAR DATOS ------------------')

    rectangulo2 = rectangulo_data.seleccionarRectangulo(1)
    rectangulo2.lado = 6
    rectangulo2.alto = 12
    rectangulo2.calcularArea()
    rectangulo2.calcularPerimetro()
    rectangulo_data.actualizarRectangulo(1, rectangulo2)


    print('------------------ ELIMINAR DATOS ------------------')

    rectangulo_data.eliminarRectangulo(1)
