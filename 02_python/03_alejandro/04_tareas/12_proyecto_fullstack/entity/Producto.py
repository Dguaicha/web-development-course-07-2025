class Producto:

    id = 0
    producto = ''
    empleado = ''
    nomina = 0.0
    cantidad = 0
    precio = 0.0
    total = 0.0

    def __init__(self,id,producto,cantidad,precio,total,empleado,nomina):
        self.id = id
        self.producto = producto
        self.cantidad = cantidad
        self.precio = precio
        self.total = total
        self.empleado = empleado
        self.nomina = nomina

    def calcularTotal(self):
        self.total = self.cantidad * self.precio

    def mostrarResultados(self):
        print('Producto ',self.id,self.producto,self.total)

    def __str__(self):
        return f"{self.id}. {self.producto} = {self.total}"