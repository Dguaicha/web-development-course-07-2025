// Con Rectangulo (lado, alto, perimetro, area)
class Rectangulo {
    
    base = 0.0
    altura = 0.0

    area = 0.0
    perimetro = 0.0

    constructor(base, altura) {
        this.base = base;
        this.altura = altura;

        this.area = 0.0
        this.perimetro = 0.0
    }

   getArea() {
        //return this.base * this.altura;

        this.area = this.base * this.altura;
    }

    getPerimetro() {
        //return 2 * (this.base + this.altura);

        this.perimetro = 2 * (this.base + this.altura);
    }
}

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
    let ejecutarFiltro2 = rectangulo => rectangulo.getArea() > 50; // Devuelve (return AUTO) True/False SIEMPRE --> Filter

    let lista_filtrada1 = lista1.filter(ejecutarFiltro2);

    console.log(lista_filtrada1);
}

function ejecutarCalculo1(rectangulo) {
    // MAP Devuelve (return AUTO) OBJETO SIEMPRE --> Map

    rectangulo.getArea();

    rectangulo.area = rectangulo.area * 100 

    return rectangulo;
}

function procesarCalculo() {
    let lista1 = [
        new Rectangulo(5, 10),
        new Rectangulo(10, 5),
        new Rectangulo(7, 8),
        new Rectangulo(8, 7)
    ];

    // Funcion Normal
    //let lista_calculada1 = lista1.map(ejecutarCalculo1);

    // Funcion Lambda
    let ejecutarCalculo2 = rectangulo => {
        rectangulo.getArea();
        rectangulo.area = rectangulo.area * 100 
        return rectangulo;
    }

    let lista_calculada1 = lista1.map(ejecutarCalculo2);

    console.log(lista_calculada1);
}

function ejecutarSuma1(area_total, areax) {
    let resultado = area_total +areax;
    return resultado;
}

function procesarSuma() {
    let lista1 = [
        new Rectangulo(5, 10),
        new Rectangulo(10, 5),
        new Rectangulo(7, 8),
        new Rectangulo(8, 7)
    ];

    let areas = []

    for(let rectangulox of lista1) {
        rectangulox.getArea()

        areas.push(rectangulox.area)
    }

    console.log(areas)

    // Funcion Normal
    let  total_sumada1 = areas.reduce(ejecutarSuma1,0)

    // Funcion Lambda
    let ejecutarSuma2 = (area_total, areax) => area_total + areax;

    //let total_sumada1 = areas.reduce(ejecutarSuma2,0);

    console.log(total_sumada1);
}

//procesarFiltro();

//procesarCalculo()

procesarSuma()