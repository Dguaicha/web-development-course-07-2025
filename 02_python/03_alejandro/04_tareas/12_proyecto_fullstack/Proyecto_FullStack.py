from flask import Flask,request,render_template

from data.ProductoData import ProductoData
from entity.Producto import Producto

app = Flask(__name__)

@app.route('/')
def getIndex():
    return '<h1>Hola Mundo</h1>'

@app.route('/menu')
def getMenuPrincipal():

    productoData1 = ProductoData()
    
    productoData1.seleccionarDatos()
   
    return render_template('Productos.html',productos = productoData1.productos)

@app.route('/producto/<id>')
def getProducto(id):

    id = int(id)

    productoData1 = ProductoData()

    productoData1.seleccionarDato(id)

    producto1 = productoData1.producto1

    return render_template('Producto.html',producto1 = producto1)

@app.route('/productos')
def getProductos():

    productoData1 = ProductoData()
    
    productoData1.seleccionarDatos()
   
    return render_template('Productos.html',productos = productoData1.productos)

@app.route('/form_producto')
def getFormProducto():
    return render_template('FormProducto.html')

@app.route('/form_eliminar_producto/<id>')
def getFormEliminarProducto(id):
    productoData1 = ProductoData()

    id = int(id)    
    productoData1.seleccionarDato(id)
    producto1 = productoData1.producto1

    return render_template('FormEliminarProducto.html', producto1 = producto1)

@app.route('/form_actualizar_producto/<id>')
def getFormActualizarProducto(id):
    productoData1 = ProductoData()

    id = int(id)    
    productoData1.seleccionarDato(id)
    producto1 = productoData1.producto1

    return render_template('FormActualizarProducto.html', producto1 = producto1)

@app.route('/nuevo_producto',methods = ['POST'])
def getProcesarProducto():

    productoData1 = ProductoData()

    producto1 = Producto(0,'','',0.0,0,0.0,0.0)

    if request.method == 'POST':
        producto1.producto = request.form['producto']
        producto1.cantidad = int(request.form['cantidad'])
        producto1.precio = float(request.form['precio'])
        producto1.empleado = request.form['empleado']
        producto1.nomina = float(request.form['nomina'])

    producto1.calcularTotal()

    productoData1.ingresarDatos(producto1)

    return render_template('Confirmacion.html',mensaje = productoData1.mensaje)

@app.route('/eliminar_producto',methods = ['POST'])
def getProcesarEliminarProducto():

    productoData1 = ProductoData()

    id=0
   
    if request.method == 'POST':
        id = request.form['id']

    productoData1.eliminarDatos(id)

    return render_template('Confirmacion.html',mensaje = productoData1.mensaje)

@app.route('/actualizar_producto',methods = ['POST'])
def getProcesarActualizarProducto():

    productoData1 = ProductoData()

    producto1 = Producto(0,'','',0.0,0,0.0,0.0)

    if request.method == 'POST':
        producto1.id = request.form['id']
        producto1.producto = request.form['producto']
        producto1.cantidad = int(request.form['cantidad'])
        producto1.precio = float(request.form['precio'])
        producto1.empleado = request.form['empleado']
        producto1.nomina = float(request.form['nomina'])

    producto1.calcularTotal()

    productoData1.actualizarDatos(producto1)

    return render_template('Confirmacion.html',mensaje = productoData1.mensaje)

if __name__ == "__main__":
    app.run()