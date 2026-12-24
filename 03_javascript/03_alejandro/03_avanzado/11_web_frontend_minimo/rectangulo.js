class Rectangulo {
    constructor(longitud, altura) {
        this.longitud = longitud;
        this.altura = altura;
        this.perimetro = 2 * (this.longitud + this.altura);
    }
    get area() {
        return this.longitud * this.altura;
    }
    calcularArea() {
        return this.area;
    }
    calcularPerimetro() {
        this.perimetro = 2 * (this.longitud + this.altura);
        return this.perimetro;
    }
    mostrarResultados() {
        console.log('Area:', this.area);
        console.log('Perimetro:', this.perimetro);
    }
}