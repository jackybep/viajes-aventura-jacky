from model.ConexionBDD import ConexionBDD
import mysql.connector


# AGREGAR DESTINO
def agregarDestino(destino):

    conexion = ConexionBDD()

    if conexion is None:
        return False

    cursor = conexion.cursor()

    try:
        sql = """
            INSERT INTO destino (nombre, descripcion, costo)
            VALUES (%s, %s, %s)
        """

        valores = (
            destino.getNombre(),
            destino.getDescripcion(),
            destino.getCosto()
        )

        cursor.execute(sql, valores)
        conexion.commit()

        print("Destino agregado correctamente")
        return True

    except mysql.connector.Error as error:
        print("Error al agregar destino:", error)
        conexion.rollback()
        return False

    finally:
        cursor.close()
        conexion.close()


# LISTAR DESTINOS
def listarDestinos():

    conexion = ConexionBDD()

    if conexion is None:
        return []

    cursor = conexion.cursor(dictionary=True)

    try:
        sql = "SELECT * FROM destino"

        cursor.execute(sql)

        destinos = cursor.fetchall()

        return destinos

    except mysql.connector.Error as error:
        print("Error al listar destinos:", error)
        return []

    finally:
        cursor.close()
        conexion.close()


# EDITAR DESTINO
def editarDestino(id, destino):

    conexion = ConexionBDD()

    if conexion is None:
        return False

    cursor = conexion.cursor()

    try:
        sql = """
            UPDATE destino
            SET nombre = %s,
                descripcion = %s,
                costo = %s
            WHERE id_destino = %s
        """

        valores = (
            destino.getNombre(),
            destino.getDescripcion(),
            destino.getCosto(),
            id
        )

        cursor.execute(sql, valores)
        conexion.commit()

        if cursor.rowcount > 0:
            print("Destino modificado correctamente")
            return True
        else:
            print("No se encontró el destino")
            return False

    except mysql.connector.Error as error:
        print("Error al editar destino:", error)
        conexion.rollback()
        return False

    finally:
        cursor.close()
        conexion.close()


# ELIMINAR DESTINO
# Primero se revisa con un SELECT si el destino está en algún paquete.
# Si está, no se borra (la BD tampoco lo dejaría: ON DELETE RESTRICT).
def eliminarDestino(id):

    conexion = ConexionBDD()

    if conexion is None:
        return False

    cursor = conexion.cursor()

    try:
        sql = "SELECT COUNT(*) FROM paquete_destino WHERE id_destino = %s"
        cursor.execute(sql, (id,))
        cantidad = cursor.fetchone()[0]

        if cantidad > 0:
            print("No se puede eliminar: el destino está en", cantidad, "paquete(s)")
            return False

        sql = "DELETE FROM destino WHERE id_destino = %s"

        valores = (id,)

        cursor.execute(sql, valores)
        conexion.commit()

        if cursor.rowcount > 0:
            print("Destino eliminado correctamente")
            return True
        else:
            print("No se encontró el destino")
            return False

    except mysql.connector.Error as error:
        print("Error al eliminar destino:", error)
        conexion.rollback()
        return False

    finally:
        cursor.close()
        conexion.close()
