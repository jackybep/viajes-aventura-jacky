from model.ConexionBDD import ConexionBDD
from model.PaqueteTuristico import PaqueteTuristico
from model.Destino import Destino
from controller.PaqueteController import listarDestinosPaquete
import mysql.connector


# RESERVAR PAQUETE

def reservarPaquete(idUsuario, idPaquete, reserva):

    conexion = ConexionBDD()

    if conexion is None:
        return False

    cursor = conexion.cursor(dictionary=True)

    try:
        # 1) Buscar el paquete
        sql = "SELECT * FROM paquete_turistico WHERE id_paquete = %s"
        cursor.execute(sql, (idPaquete,))
        filaPaquete = cursor.fetchone()

        if filaPaquete is None:
            print("No se encontró el paquete")
            return False

        paquete = PaqueteTuristico(
            filaPaquete["nombre"],
            filaPaquete["fecha_inicio"],
            filaPaquete["fecha_fin"],
            filaPaquete["cupos"]
        )

        # 2) Agregarle sus destinos (para calcular el costo con el model)
        #    (se reutiliza listarDestinosPaquete de PaqueteController)
        for fila in listarDestinosPaquete(idPaquete):
            paquete.agregarDestino(Destino(fila["nombre"], fila["descripcion"], fila["costo"]))

        if len(paquete.getDestinos()) == 0:
            print("El paquete no tiene destinos, no se puede reservar")
            return False

        # 3) Revisar cupos y calcular el total con los métodos de los model
        if not paquete.tieneCupos(reserva.getCantidadPersonas()):
            print("No hay cupos suficientes")
            return False

        reserva.calcularTotal(paquete.calcularCostoTotal())

        # 4) Guardar la reserva
        sql = """
            INSERT INTO reserva (id_usuario, id_paquete, fecha_reserva,
                                 cantidad_personas, total, estado)
            VALUES (%s, %s, %s, %s, %s, %s)
        """

        valores = (
            idUsuario,
            idPaquete,
            reserva.getFechaReserva(),
            reserva.getCantidadPersonas(),
            reserva.getTotal(),
            reserva.getEstado()
        )

        cursor.execute(sql, valores)

        # 5) Descontar cupos. "cupos >= %s" evita quedar en negativo
        #    si otra persona reservó justo al mismo tiempo.
        sql = """
            UPDATE paquete_turistico
            SET cupos = cupos - %s
            WHERE id_paquete = %s AND cupos >= %s
        """

        valores = (reserva.getCantidadPersonas(), idPaquete, reserva.getCantidadPersonas())

        cursor.execute(sql, valores)

        if cursor.rowcount == 0:
            print("No hay cupos suficientes")
            conexion.rollback()
            return False

        conexion.commit()

        # round() solo para mostrar el total sin decimales
        print("Reserva realizada correctamente. Total: $", round(reserva.getTotal()))
        return True

    except mysql.connector.Error as error:
        print("Error al reservar paquete:", error)
        conexion.rollback()
        return False

    finally:
        cursor.close()
        conexion.close()


# HISTORIAL DEL CLIENTE
def historialCliente(idUsuario):

    conexion = ConexionBDD()

    if conexion is None:
        return []

    cursor = conexion.cursor(dictionary=True)

    try:
        sql = "SELECT * FROM reserva WHERE id_usuario = %s"

        valores = (idUsuario,)

        cursor.execute(sql, valores)

        reservas = cursor.fetchall()

        return reservas

    except mysql.connector.Error as error:
        print("Error al listar historial:", error)
        return []

    finally:
        cursor.close()
        conexion.close()


# SOLICITAR CANCELACIÓN (cliente)
# Solo si la reserva es de ese cliente y está 'confirmada'.
def solicitarCancelacion(idReserva, idUsuario):

    conexion = ConexionBDD()

    if conexion is None:
        return False

    cursor = conexion.cursor()

    try:
        sql = """
            UPDATE reserva
            SET estado = 'cancelacion_solicitada'
            WHERE id_reserva = %s AND id_usuario = %s AND estado = 'confirmada'
        """

        valores = (idReserva, idUsuario)

        cursor.execute(sql, valores)
        conexion.commit()

        if cursor.rowcount > 0:
            print("Solicitud de cancelación enviada")
            return True
        else:
            print("No se encontró una reserva confirmada con ese número")
            return False

    except mysql.connector.Error as error:
        print("Error al solicitar cancelación:", error)
        conexion.rollback()
        return False

    finally:
        cursor.close()
        conexion.close()


# LISTAR SOLICITUDES DE CANCELACIÓN (administrador)
def listarSolicitudes():

    conexion = ConexionBDD()

    if conexion is None:
        return []

    cursor = conexion.cursor(dictionary=True)

    try:
        sql = "SELECT * FROM reserva WHERE estado = 'cancelacion_solicitada'"

        cursor.execute(sql)

        solicitudes = cursor.fetchall()

        return solicitudes

    except mysql.connector.Error as error:
        print("Error al listar solicitudes:", error)
        return []

    finally:
        cursor.close()
        conexion.close()


# APROBAR CANCELACIÓN (administrador)
# Solo si está en 'cancelacion_solicitada'. Pasa a 'cancelada' y devuelve los cupos al paquete.
def aprobarCancelacion(idReserva):

    conexion = ConexionBDD()

    if conexion is None:
        return False

    cursor = conexion.cursor(dictionary=True)

    try:
        sql = """
            SELECT id_paquete, cantidad_personas FROM reserva
            WHERE id_reserva = %s AND estado = 'cancelacion_solicitada'
        """
        cursor.execute(sql, (idReserva,))
        fila = cursor.fetchone()

        if fila is None:
            print("No se encontró una solicitud de cancelación con ese número")
            return False

        sql = "UPDATE reserva SET estado = 'cancelada' WHERE id_reserva = %s"
        cursor.execute(sql, (idReserva,))

        sql = "UPDATE paquete_turistico SET cupos = cupos + %s WHERE id_paquete = %s"
        cursor.execute(sql, (fila["cantidad_personas"], fila["id_paquete"]))

        # Un solo commit: se cancela y se liberan cupos juntos, o nada
        conexion.commit()

        print("Cancelación aprobada, cupos liberados")
        return True

    except mysql.connector.Error as error:
        print("Error al aprobar cancelación:", error)
        conexion.rollback()
        return False

    finally:
        cursor.close()
        conexion.close()


# RECHAZAR CANCELACIÓN (administrador)
# Solo si está en 'cancelacion_solicitada'. Vuelve a 'confirmada'.
def rechazarCancelacion(idReserva):

    conexion = ConexionBDD()

    if conexion is None:
        return False

    cursor = conexion.cursor()

    try:
        sql = """
            UPDATE reserva
            SET estado = 'confirmada'
            WHERE id_reserva = %s AND estado = 'cancelacion_solicitada'
        """

        valores = (idReserva,)

        cursor.execute(sql, valores)
        conexion.commit()

        if cursor.rowcount > 0:
            print("Cancelación rechazada, la reserva sigue confirmada")
            return True
        else:
            print("No se encontró una solicitud de cancelación con ese número")
            return False

    except mysql.connector.Error as error:
        print("Error al rechazar cancelación:", error)
        conexion.rollback()
        return False

    finally:
        cursor.close()
        conexion.close()
