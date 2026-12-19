from model.ConexionBDD import ConexionBDD
from model.PaqueteTuristico import PaqueteTuristico
from model.Destino import Destino
import mysql.connector


# AGREGAR PAQUETE
# idDestino es la lista de ids que eligió el administrador después de listar los destinos.
# Guarda el paquete y una fila en paquete_destino por cada id.
def agregarPaquete(paquete, idDestino):

    conexion = ConexionBDD()

    if conexion is None:
        return False

    cursor = conexion.cursor()

    try:
        # se revisa que el destino
        sql = "SELECT COUNT(*) FROM destino WHERE id_destino = %s"

        for i in idDestino:
            cursor.execute(sql, (i,))
            cantidad = cursor.fetchone()[0]

            if cantidad == 0:
                print("No existe el destino con id", i)
                return False

        sql = """
            INSERT INTO paquete_turistico (nombre, fecha_inicio, fecha_fin, cupos)
            VALUES (%s, %s, %s, %s)
        """

        valores = (
            paquete.getNombre(),
            paquete.getFechaInicio(),
            paquete.getFechaFin(),
            paquete.getCupos()
        )

        cursor.execute(sql, valores)

        
        idPaquete = cursor.lastrowid

        sql = """
            INSERT INTO paquete_destino (id_paquete, id_destino)
            VALUES (%s, %s)
        """

        for i in idDestino:
            cursor.execute(sql, (idPaquete, i))

        
        conexion.commit()

        print("Paquete agregado correctamente")
        return True

    except mysql.connector.Error as error:
        print("Error al agregar paquete:", error)
        conexion.rollback()
        return False

    finally:
        cursor.close()
        conexion.close()


# LISTAR PAQUETES
# A cada paquete se le agrega "costo_por_persona", calculado por el model
# (PaqueteTuristico.calcularCostoTotal suma el costo de sus destinos).
def listarPaquetes():

    conexion = ConexionBDD()

    if conexion is None:
        return []

    cursor = conexion.cursor(dictionary=True)

    try:
        sql = "SELECT * FROM paquete_turistico"

        cursor.execute(sql)

        paquetes = cursor.fetchall()

        for fila in paquetes:
            paquete = PaqueteTuristico(
                fila["nombre"],
                fila["fecha_inicio"],
                fila["fecha_fin"],
                fila["cupos"]
            )

            for d in listarDestinosPaquete(fila["id_paquete"]):
                paquete.agregarDestino(Destino(d["nombre"], d["descripcion"], d["costo"]))

            fila["costo_por_persona"] = paquete.calcularCostoTotal()

        return paquetes

    except mysql.connector.Error as error:
        print("Error al listar paquetes:", error)
        return []

    finally:
        cursor.close()
        conexion.close()


# LISTAR DESTINOS DE UN PAQUETE

def listarDestinosPaquete(idPaquete):

    conexion = ConexionBDD()

    if conexion is None:
        return []

    cursor = conexion.cursor(dictionary=True)

    try:
        sql = "SELECT * FROM paquete_destino WHERE id_paquete = %s"

        valores = (idPaquete,)

        cursor.execute(sql, valores)

        vinculos = cursor.fetchall()

        destinos = []

        sql = "SELECT * FROM destino WHERE id_destino = %s"

        for vinculo in vinculos:
            cursor.execute(sql, (vinculo["id_destino"],))
            destino = cursor.fetchone()

            if destino is not None:
                destinos.append(destino)

        return destinos

    except mysql.connector.Error as error:
        print("Error al listar destinos del paquete:", error)
        return []

    finally:
        cursor.close()
        conexion.close()


# EDITAR PAQUETE

def editarPaquete(id, paquete):

    conexion = ConexionBDD()

    if conexion is None:
        return False

    cursor = conexion.cursor()

    try:
        sql = """
            UPDATE paquete_turistico
            SET nombre = %s,
                fecha_inicio = %s,
                fecha_fin = %s,
                cupos = %s
            WHERE id_paquete = %s
        """

        valores = (
            paquete.getNombre(),
            paquete.getFechaInicio(),
            paquete.getFechaFin(),
            paquete.getCupos(),
            id
        )

        cursor.execute(sql, valores)
        conexion.commit()

        if cursor.rowcount > 0:
            print("Paquete modificado correctamente")
            return True
        else:
            print("No se encontró el paquete")
            return False

    except mysql.connector.Error as error:
        print("Error al editar paquete:", error)
        conexion.rollback()
        return False

    finally:
        cursor.close()
        conexion.close()


# ELIMINAR PAQUETE

def eliminarPaquete(id):

    conexion = ConexionBDD()

    if conexion is None:
        return False

    cursor = conexion.cursor()

    try:
        sql = "SELECT COUNT(*) FROM reserva WHERE id_paquete = %s"
        cursor.execute(sql, (id,))
        cantidad = cursor.fetchone()[0]

        if cantidad > 0:
            print("No se puede eliminar: el paquete tiene", cantidad, "reserva(s)")
            return False

        sql = "DELETE FROM paquete_turistico WHERE id_paquete = %s"

        valores = (id,)

        cursor.execute(sql, valores)
        conexion.commit()

        if cursor.rowcount > 0:
            print("Paquete eliminado correctamente")
            return True
        else:
            print("No se encontró el paquete")
            return False

    except mysql.connector.Error as error:
        print("Error al eliminar paquete:", error)
        conexion.rollback()
        return False

    finally:
        cursor.close()
        conexion.close()


# ASIGNAR DESTINO A UN PAQUETE

def asignarDestino(idPaquete, i):

    conexion = ConexionBDD()

    if conexion is None:
        return False

    cursor = conexion.cursor()

    try:
        sql = """
            SELECT COUNT(*) FROM paquete_destino
            WHERE id_paquete = %s AND id_destino = %s
        """
        cursor.execute(sql, (idPaquete, i))
        cantidad = cursor.fetchone()[0]

        if cantidad > 0:
            print("Ese destino ya está en el paquete")
            return False

        sql = """
            INSERT INTO paquete_destino (id_paquete, id_destino)
            VALUES (%s, %s)
        """

        valores = (idPaquete, i)

        cursor.execute(sql, valores)
        conexion.commit()

        print("Destino asignado al paquete correctamente")
        return True

    except mysql.connector.Error as error:
        print("Error al asignar destino:", error)
        conexion.rollback()
        return False

    finally:
        cursor.close()
        conexion.close()


# QUITAR DESTINO DE UN PAQUETE
def quitarDestino(idPaquete, i):

    conexion = ConexionBDD()

    if conexion is None:
        return False

    cursor = conexion.cursor()

    try:
        sql = """
            DELETE FROM paquete_destino
            WHERE id_paquete = %s AND id_destino = %s
        """

        valores = (idPaquete, i)

        cursor.execute(sql, valores)
        conexion.commit()

        if cursor.rowcount > 0:
            print("Destino quitado del paquete correctamente")
            return True
        else:
            print("Ese destino no estaba en el paquete")
            return False

    except mysql.connector.Error as error:
        print("Error al quitar destino:", error)
        conexion.rollback()
        return False

    finally:
        cursor.close()
        conexion.close()
