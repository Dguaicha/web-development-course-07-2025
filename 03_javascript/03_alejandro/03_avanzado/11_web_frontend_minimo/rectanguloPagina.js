
let productos = [];

function procesarFormularioClase() {
    let longitud = Number(document.getElementById('longitud').value)
    let altura = Number(document.getElementById('altura').value)

    let rectangulo1 = new Rectangulo(longitud, altura)
    rectangulo1.calcularArea()
    rectangulo1.calcularPerimetro()
    rectangulo1.mostrarResultados()

    const areaElement = document.getElementById('area')
    if (areaElement) {
        areaElement.value = rectangulo1.area
    }
    const perimetroElement = document.getElementById('perimetro')
    if (perimetroElement) {
        perimetroElement.value = rectangulo1.perimetro
    }

    productos.push(rectangulo1)
    actualizarTablaRectangulos()
}

function actualizarTablaRectangulos() {
    let tablaDatos = `<table border="1" cellspacing="0" cellpadding="0">
        <tr>
            <td>Longitud</td>
            <td>Altura</td>
            <td>Area</td>
            <td>Perimetro</td>
        </tr>`;
    for (let productox of productos) {
        tablaDatos += `
        <tr>
            <td>${productox.longitud}</td>
            <td>${productox.altura}</td>
            <td>${productox.area}</td>
            <td>${productox.perimetro}</td>
        </tr>`;
    }
    tablaDatos += `</table>`;
    document.getElementById('tabla_rectangulos').innerHTML = tablaDatos;
}