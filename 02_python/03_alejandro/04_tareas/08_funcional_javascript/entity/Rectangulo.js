class Rectangulo {

    base = 0.0
    altura = 0.0

    area = 0.0
    perimetro = 0.0

    constructor(base, altura) {
        this.base = base;
        this.altura = altura;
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