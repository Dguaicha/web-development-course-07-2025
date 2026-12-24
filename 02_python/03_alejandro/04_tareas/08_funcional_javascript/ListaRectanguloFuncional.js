// Con Rectangulo (lado, alto, perimetro, area)

function ejecutarFiltro1(rectangulo) {
    let condicion = rectangulo.getArea() > 50;
    return condicion;
}

function procesarFiltro() {
    let lista1 = [
        new Rectangulo(5, 10),
        new Rectangulo(10, 5),
        new Rectangulo(7, 8),
        new Rectangulo(8, 7)
    ];

    // Funcion Normal
    //let lista_filtrada1 = lista1.filter(ejecutarFiltro1)

    // Funcion Lambda
    let ejecutarFiltro2 = rectangulo => rectangulo.getArea() > 50;

    let lista_filtrada1 = lista1.filter(ejecutarFiltro2);

    console.log(lista_filtrada1);
}

function ejecutarCalculo1(rectangulo) {
    let resultado = rectangulo.getArea();
    return resultado;
}

function procesarCalculo() {
    let lista1 = [
        new Rectangulo(5, 10),
        new Rectangulo(10, 5),
        new Rectangulo(7, 8),
        new Rectangulo(8, 7)
    ];

    // Funcion Normal
    let lista_calculada1 = lista1.map(ejecutarCalculo1);

    // Funcion Lambda
    let ejecutarCalculo2 = rectangulo => rectangulo.getArea();

    //let lista_calculada1 = lista1.map(ejecutarCalculo2);

    console.log(lista_calculada1);
}

function ejecutarSuma1(rectangulo1, rectangulo2) {
    let resultado = rectangulo1.getArea() + rectangulo2.getArea();
    return resultado;
}

function procesarSuma() {
    let lista1 = [
        new Rectangulo(5, 10),
        new Rectangulo(10, 5),
        new Rectangulo(7, 8),
        new Rectangulo(8, 7)
    ];

    // Funcion Normal
    //let  lista_sumada1 = lista1.reduce(ejecutarSuma1)

    // Funcion Lambda
    let ejecutarSuma2 = (rectangulo1, rectangulo2) => rectangulo1.getArea() + rectangulo2.getArea();

    let lista_sumada1 = lista1.reduce(ejecutarSuma2);

    console.log(lista_sumada1);
}

procesarFiltro();

//procesarCalculo()

//procesarSuma()