if __name__ == "__main__":

    # Nombre = valor --> comentario

    # 1) Crear / Declarar Variable 
    forma = "rectangulo"

    longitud = 7

    altura = 4

    # 2) Procesar variables
    perimetro = 2 * (longitud + altura)
    area = longitud * altura

    # 3) Mostrar resultados
    print(forma, perimetro, area)
    
    if area > 20:
        print('Es un rectangulo grande')
    else:
        print('Es un rectangulo pequeño')