# Solo con Rectangulo (lado, alto, perimetro, area)
# Nada de Html o Grafica
# Devolver json (objeto o lista)
# Nuevo se usa json en vez de form

from flask import Flask,request,render_template
from flask_cors import CORS 
from flask import jsonify

from data.RectanguloData import RectanguloData
from entity.Rectangulo import Rectangulo

app = Flask(__name__)

CORS(app)

@app.route('/')
def getIndex():
    return {'mensaje': 'Hola Mundo'}

@app.route('/rectangulo/<id>')
def getRectangulo(id):
    id = int(id)
    rectanguloData1 = RectanguloData()
    rectanguloData1.seleccionarRectangulo(id)
    rectangulo1 = rectanguloData1.rectangulo1
    return jsonify(rectangulo1.convertirJson())

@app.route('/rectangulos')
def getRectangulos():
    rectangulos_json = []
    rectangulo_json = None
    rectanguloData1 = RectanguloData()
    rectanguloData1.obtenerRectangulos()
    
    for rectangulox in rectanguloData1.rectangulos:
        rectangulo_json = rectangulox.convertirJson()
        rectangulos_json.append(rectangulo_json)

    return jsonify(rectangulos_json)

@app.route('/nuevo_rectangulo', methods=['POST'])
def getProcesarRectangulo():
    rectanguloData1 = RectanguloData()
    rectangulo1 = Rectangulo(0, 0, 0, 0.0, 0.0)

    if request.method == 'POST':
        rectangulo1.lado = int(request.json['lado'])
        rectangulo1.alto = int(request.json['alto'])

    rectangulo1.calcularArea()
    rectangulo1.calcularPerimetro()

    rectanguloData1.guardarRectangulo(rectangulo1)

    return {'mensaje': 'Rectangulo guardado exitosamente.'}

if __name__ == '__main__':
    app.run()
