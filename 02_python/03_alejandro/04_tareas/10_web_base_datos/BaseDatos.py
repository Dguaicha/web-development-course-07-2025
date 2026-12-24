from flask import Flask,request,render_template

# Path: web_07_2025\02_python\01_instructor\03_avanzado\06_web\06_base_datos\*

from data.RectanguloData import RectanguloData
from entity.Rectangulo import Rectangulo

app = Flask(__name__)

@app.route('/')
def getIndex():

    return '<h1>Hola Mundo</h1>'

@app.route('/rectangulo/<id>')
def getRectangulo(id):
    id = int(id)

    rectanguloData1 = RectanguloData()
    rectanguloData1.seleccionarRectangulo(id)
    rectangulo1 = rectanguloData1.rectangulo1

    return render_template('Rectangulo.html', rec1=rectangulo1)

@app.route('/rectangulos')
def getRectangulos():
    rectanguloData1 = RectanguloData()
    rectanguloData1.obtenerRectangulos()

    return render_template('Rectangulos.html', rectangulos=rectanguloData1.rectangulos)

@app.route('/form_rectangulo')
def getFormRectangulo():
    return render_template('FormRectangulo.html')

@app.route('/nuevo_rectangulo',methods = ['POST'])
def getProcesarRectangulo():
    rectanguloData1 = RectanguloData()
    rectangulo1 = Rectangulo(0, 0, 0.0, 0.0)

    if request.method == 'POST':
        rectangulo1.lado = float(request.form['lado'])
        rectangulo1.alto = float(request.form['alto'])

    rectangulo1.calcularArea()
    rectangulo1.calcularPerimetro()

    rectanguloData1.guardarRectangulo(rectangulo1)

    return render_template('confirmacion.html', mensaje=rectanguloData1.mensaje)


if __name__ == "__main__":
    app.run()