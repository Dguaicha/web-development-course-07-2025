from entity.Rectangulo import Rectangulo
# Con Rectangulo (lado, alto, perimetro, area)

def ejecutarFiltro1(rectangulo):
    condicion = rectangulo.getArea() > 50
    return condicion

def procesarFiltro():
    lista1 = [
        Rectangulo(5, 10),
        Rectangulo(10, 5),
        Rectangulo(7, 8),
        Rectangulo(8, 7)
    ]

    # Filter with lambda and correct method
    lista_filtrada1 = filter(lambda r: r.calcularArea() > 50, lista1)

    # Print the filtered rectangles
    print(list(lista_filtrada1))

def ejecutarCalculo1(rectangulo):
    resultado = rectangulo.getArea()
    return resultado

def procesarCalculo():
    lista1 = [
        Rectangulo(5, 10),
        Rectangulo(10, 5),
        Rectangulo(7, 8),
        Rectangulo(8, 7)
    ]

    lista_calculada1 = map(lambda r: r.calcularArea(), lista1)

    # Print areas
    print(list(lista_calculada1))

def ejecutarSuma1(rectangulo1, rectangulo2):
    resultado = rectangulo1.getArea() + rectangulo2.getArea()
    return resultado

def procesarSuma():
    from functools import reduce

    lista1 = [
        Rectangulo(5, 10),
        Rectangulo(10, 5),
        Rectangulo(7, 8),
        Rectangulo(8, 7)
    ]

    # Get areas
    areas = map(lambda r: r.calcularArea(), lista1)

    # Sum all areas
    total_area = reduce(lambda a, b: a + b, areas)

    print(f"Suma total de áreas: {total_area}")

if __name__ == "__main__":

    procesarFiltro()

    procesarCalculo()

    procesarSuma()
