if __name__ == "__main__":
    #Formato:
    #nombre = [valor1, valor2, valor3]
    #Excel = Columna/Fila
    
    paises = ['Venezuela','Colombia','Ecuador']

    print('------------- PAISES 1 --------------')
    print(paises)

    paises.append('Peru')
    paises.append('Bolivia')

    print('------------- PAISES 2 --------------')
    print(paises)

    print('------------- PAISES INDICES --------------')
    print(paises[2])
    print(paises[4])

    print('------------- PAISES REPETITIVAS --------------')

    for paisx in paises:
        print('Pais = ',paisx)