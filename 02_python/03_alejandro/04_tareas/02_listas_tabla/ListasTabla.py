# Path: 02_python\01_instructor\02_intermedio\01_listas\ListasTabla.py

# con Rectangulo (lado, alto, perimetro, area)

if __name__ == "__main__":
    
    rectangulos = [] #lista de filas = tabla 

    rectangulo1 = [4, 5, 0.0, 0.0] #lista de celdas/ variables = fila
    rectangulos.append(rectangulo1)

    rectangulo2 = [6, 3, 0.0, 0.0] #lista de celdas/ variables = fila
    rectangulos.append(rectangulo2)

    rectangulo3 = [2, 8, 0.0, 0.0] #lista de celdas/ variables = fila
    rectangulos.append(rectangulo3)

    print('------------- RECTANGULOS TABLA 1 --------------')
    print(rectangulos)

    print('------------- RECTANGULOS TABLA 2 --------------')
    for rectangulo in rectangulos:
        print(rectangulo)

    print('------------- RECTANGULOS TABLA 3 AREA Y PERIMETRO --------------')
    #calculo
    for rectangulo in rectangulos:
        rectangulo[2] = rectangulo[0] * rectangulo[1]
        rectangulo[3] = 2 * (rectangulo[0] + rectangulo[1])
    #imprimo resultados
    for rectangulo in rectangulos:  
        print(rectangulo)