import pymysql

from entity.Producto import Producto

class ProductoData:

    HOST='localhost'
    USER='root'
    PASS=''
    DB='facturacion'    # 'facturacion', 'facturacion_final', 'facturacion7'

    db1 = None
    producto1 = None
    productos = []
    mensaje = ''

    def __init__(self):
        self.db1 = None
        self.producto1 = None
        self.productos = []

    def getConexion(self):

        self.db1 = pymysql.connect(host=self.HOST,user=self.USER,password=self.PASS,db=self.DB)

    def seleccionarDatos(self):

        self.getConexion()

        cursor1 = self.db1.cursor()

        sql1 = 'SELECT * FROM factura'

        cursor1.execute(sql1)

        datos1 = cursor1.fetchall()

        for datox in datos1:

            self.producto1 = Producto(datox[0],datox[1],datox[2],datox[3],datox[4], datox[5],datox[6])
            self.productos.append(self.producto1)            

        self.db1.close()

    def seleccionarDato(self,id):

        self.getConexion()

        cursor1 = self.db1.cursor()

        sql1 = 'SELECT * FROM factura WHERE id=' + str(id)

        cursor1.execute(sql1)

        datos1 = cursor1.fetchall()

        for datox in datos1:

            self.producto1 = Producto(datox[0],datox[1],datox[2],datox[3],datox[4], datox[5],datox[6])
            break

        self.db1.close()

    def ingresarDatos(self,producto2):

        self.getConexion()

        cursor1 = self.db1.cursor()

        sql1 = f"INSERT INTO factura(producto,cantidad,precio,total,empleado,nomina) VALUES ('{producto2.producto}', {producto2.cantidad}, {producto2.precio}, {producto2.total}, '{producto2.empleado}', {producto2.nomina});"

        #print(sql1)

        cursor1.execute(sql1)

        self.db1.commit()

        self.db1.close()

        self.mensaje = 'Datos Ingresados Correctamente.....'

        print(self.mensaje)

    def actualizarDatos(self,producto2):

        self.getConexion()

        cursor1 = self.db1.cursor()

        sql1 = f"UPDATE factura SET producto='{producto2.producto}',  cantidad={producto2.cantidad}, precio={producto2.precio}, total={producto2.total}, empleado='{producto2.empleado}', nomina={producto2.nomina} WHERE id={producto2.id};"

        #print(sql1)

        cursor1.execute(sql1)

        self.db1.commit()

        self.db1.close()

        self.mensaje = 'Datos Actualizados Correctamente.....'

        print(self.mensaje)

    def eliminarDatos(self,id):

        self.getConexion()

        cursor1 = self.db1.cursor()

        sql1 = f"DELETE FROM factura WHERE id={id};"

        #print(sql1)

        cursor1.execute(sql1)

        self.db1.commit()

        self.db1.close()

        self.mensaje = 'Datos Eliminados Correctamente.....'

        print(self.mensaje)