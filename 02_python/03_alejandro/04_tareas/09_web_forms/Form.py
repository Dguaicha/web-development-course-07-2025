from flask import Flask,render_template,request

from entity.Rectangulo import Rectangulo

app = Flask(__name__)

# Path: \02_python\01_instructor\03_avanzado\06_web\05_forms

#Lo mismo pero con Rectangulo (lado, alto, perimetro, area)

@app.route('/')
def getIndex():
    return '<h1>Hola Mundo</h1>'

@app.route('/form_rectangulo')
def getFormRectangulo():

    return render_template('FormRectangulo.html')

@app.route('/procesar_rectangulo',methods = ['POST'])
def getProcesarRectangulo():

    rectangulo1 = Rectangulo(3,4,0,0)

    if request.method == 'POST':
        rectangulo1.lado = float(request.form['lado'])
        rectangulo1.alto = float(request.form['alto'])

    rectangulo1.calcularArea()
    rectangulo1.calcularPerimetro()

    return render_template('Rectangulo.html',rectangulo1 = rectangulo1)


if __name__ == "__main__":
    app.run()