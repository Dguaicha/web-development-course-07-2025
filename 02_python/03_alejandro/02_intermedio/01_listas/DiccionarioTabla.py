if __name__ == "__main__":

    producto1 = {
        'id' : 1,
        'producto' : 'Mouse',
        'cantidad' : 3,
        'precio' : 3.3,
        'total' : 9.9
    }

    producto2 = {
        'id' : 2,
        'producto' : 'Teclado',
        'cantidad' : 5,
        'precio' : 5.5,
        'total' : 25.25
    }

    producto3 = {
        'id' : 3,
        'producto' : 'Monitor',
        'cantidad' : 7,
        'precio' : 7.7,
        'total' : 49.49
    }


    productos = []

    productos.append(producto1)
    productos.append(producto2)
    productos.append(producto3)

    print(productos)

    for productox in productos:
        print(productox)
