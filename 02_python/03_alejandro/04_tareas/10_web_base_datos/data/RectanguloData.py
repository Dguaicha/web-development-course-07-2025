import pymysql

from entity.Rectangulo import Rectangulo

# Con Rectangulo (lado, alto, perimetro, area)

class RectanguloData:
    
    db1 = None
    rectangulo1 = None
    rectangulos = []
    mensaje = ''

    def __init__(self):
        self.db1 = None
        self.rectangulo1 = None
        self.rectangulos = []
        self.mensaje = ''

    def getDatabaseConnection(self):
        # Establecer conexión a la base de datos
        return pymysql.connect(
            host='localhost',
            user='root',
            password='',
            database='geometria' # 'geometria2'
        )

    def guardarRectangulo(self, rectangulo):
        conexion = self.getDatabaseConnection()
        cursor = conexion.cursor()
        sql = "INSERT INTO rectangulo (lado, alto, perimetro, area) VALUES (%s, %s, %s, %s)"
        cursor.execute(sql, (rectangulo.lado, rectangulo.alto, rectangulo.perimetro, rectangulo.area))
        conexion.commit()
        cursor.close()
        conexion.close()
        print("Rectángulo guardado exitosamente.")
        self.mensaje = "Rectángulo guardado exitosamente."

    def obtenerRectangulos(self):
      conexion = self.getDatabaseConnection()
      cursor = conexion.cursor()
      cursor.execute("SELECT * FROM rectangulo")
      filas = cursor.fetchall()
      rectangulos = []

      for fila in filas:
          lado = fila[1]
          alto = fila[2]
          rect = Rectangulo(lado, alto,0.0,0.0)
          rect.calcularArea()
          rect.calcularPerimetro()
          rectangulos.append(rect)

      cursor.close()
      conexion.close()

      self.rectangulos = rectangulos

      return rectangulos

    
    def seleccionarRectangulo(self, id):
      conexion = self.getDatabaseConnection()
      cursor = conexion.cursor()
      sql = "SELECT * FROM rectangulo WHERE id = %s"
      cursor.execute(sql, (id,))
      fila = cursor.fetchone()
      cursor.close()
      conexion.close()

      if fila:
          lado = float(fila[1])
          alto = float(fila[2])
          rect = Rectangulo(lado, alto,0.0,0.0)
          rect.calcularArea()
          rect.calcularPerimetro()

          self.rectangulo1 = rect

          return rect
      else:
          return None

    
    def actualizarRectangulo(self, id, rectangulo):
        conexion = self.getDatabaseConnection()
        cursor = conexion.cursor()
        sql = "UPDATE rectangulo SET lado = %s, alto = %s, perimetro = %s, area = %s WHERE id = %s"
        cursor.execute(sql, (rectangulo.lado, rectangulo.alto, rectangulo.perimetro, rectangulo.area, id))
        conexion.commit()
        cursor.close()
        conexion.close()
        print("Datos actualizados exitosamente.")

    def eliminarRectangulo(self, id):
        conexion = self.getDatabaseConnection()
        cursor = conexion.cursor()
        sql = "DELETE FROM rectangulo WHERE id = %s"
        cursor.execute(sql, (id,))
        conexion.commit()
        cursor.close()
        conexion.close()
        print("Rectángulo eliminado exitosamente.")


   