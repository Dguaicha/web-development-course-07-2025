// Path: 02_python\01_instructor\02_intermedio\01_listas\ListasTabla.py

// con Rectangulo (lado, alto, perimetro, area)

let rectangulos = [] //lista de filas = tabla 

let rectangulo1 = [4, 5, 0.0, 0.0] //lista de celdas/ variables = fila
rectangulos.push(rectangulo1)

let rectangulo2 = [6, 3, 0.0, 0.0] //lista de celdas/ variables = fila
rectangulos.push(rectangulo2)

let rectangulo3 = [2, 8, 0.0, 0.0] //lista de celdas/ variables = fila
rectangulos.push(rectangulo3)

console.log('------------- RECTANGULOS TABLA 1 --------------')
console.log(rectangulos)

console.log('------------- RECTANGULOS TABLA 2 --------------')
for (const rectangulo of rectangulos) {
    console.log(rectangulo)
}

console.log('------------- RECTANGULOS TABLA 3 AREA Y PERIMETRO --------------')
for (const rectangulo of rectangulos) {
    rectangulo[2] = rectangulo[0] * rectangulo[1]
    rectangulo[3] = 2 * (rectangulo[0] + rectangulo[1])
}
//imprimo resultados
for (let rectangulo of rectangulos) {  
    console.log(rectangulo)
}