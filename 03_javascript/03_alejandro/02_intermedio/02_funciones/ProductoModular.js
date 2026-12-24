// Rectangulo (lado, alto, perimetro, area)
// Variables globales

let longitud = 0.0;
let altura = 0.0;
let area = 0.0;
let perimetro = 0.0;

function asignarValoresVariables() {
    // Asignar valores a las variables
    longitud = 5;
    altura = 3.5;
}

function ProcesarVariables() {
    // Calcular el area y el perimetro del rectangulo
    area = longitud * altura;
    perimetro = 2 * (longitud + altura);
}

function MostrarVariablesGeneral() {
    // Mostrar el resultado general
    console.log('------------- RECTANGULO 1 --------------');
    console.log(`Longitud: ${longitud}`);
    console.log(`Altura: ${altura}`);
    console.log(`Area: ${area}`);
    console.log(`Perimetro: ${perimetro}`);
}

function MostrarVariablePregunta() {
    console.log('------------- RECTANGULO 2 PREGUNTA --------------');
    // Evaluar si el area es mayor que 20
    if (area > 20) {
        console.log('Es un rectangulo grande');
    } else {
        console.log('Es un rectangulo pequeno');
    }
}

// Llamar a las funciones correctamente
asignarValoresVariables();
ProcesarVariables();
MostrarVariablesGeneral();
MostrarVariablePregunta();