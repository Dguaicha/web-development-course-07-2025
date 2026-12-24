# Path: \02_python\01_instructor\02_intermedio\02_funciones\ProductoModular.py

# # con Rectangulo (lado, alto, perimetro, area)
# Variables globales

longitud = 0.0
altura = 0.0
area = 0.0
perimetro = 0.0

def asignarValoresVariables():
    global longitud, altura, area, perimetro
    # Asignar valores a las variables
    longitud = 5
    altura = 3.5

def ProcesarVariables():
    global longitud, altura, area, perimetro
    # Calcular el total
    area = longitud * altura
    perimetro = 2 * (longitud + altura)

def MostrarVariablesGeneral():
    global longitud, altura, area, perimetro
    # Mostrar el resultado general
    print('------------- RECTANGULO 1 --------------')
    print(f'Longitud: {longitud}')
    print(f'Altura: {altura}')
    print(f'Area: {area}')
    print(f'Perimetro: {perimetro}')

def MostrarVariablePregunta():
    global longitud, altura, area, perimetro
    print('------------- RECTANGULO 2 PREGUNTA --------------')
    # Evaluar si el área es mayor que 20
    if area > 20:
        print('Es un rectangulo grande')
    else:
        print('Es un rectangulo pequeno')

if __name__ == "__main__":
    # Llamar a las funciones correctamente con paréntesis
    asignarValoresVariables()
    ProcesarVariables()
    MostrarVariablesGeneral()
    MostrarVariablePregunta()
