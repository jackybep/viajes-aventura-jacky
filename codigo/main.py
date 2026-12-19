from datetime import date, datetime
from getpass import getpass

from model.Usuario import Usuario
from model.Destino import Destino
from model.PaqueteTuristico import PaqueteTuristico
from model.Reserva import Reserva

from controller.UsuarioController import agregarUsuario, iniciarSesion

from controller.DestinoController import (
    agregarDestino,
    listarDestinos,
    editarDestino,
    eliminarDestino
)

from controller.PaqueteController import (
    agregarPaquete,
    listarPaquetes,
    listarDestinosPaquete,
    editarPaquete,
    eliminarPaquete,
    asignarDestino,
    quitarDestino
)

from controller.ReservaController import (
    reservarPaquete,
    historialCliente,
    solicitarCancelacion,
    listarSolicitudes,
    aprobarCancelacion,
    rechazarCancelacion
)


# Todo el programa está en este archivo: primero se definen las funciones
# de cada menú y al final se llama a menuPrincipal() para empezar.


# MENÚ ADMINISTRADOR
def menuAdmin(usuario):
    while True:

        print("\n------ MENÚ ADMINISTRADOR ------")
        print("Usuario:", usuario.getNombre(), usuario.getApellido())
        print("1. Gestionar destinos")
        print("2. Gestionar paquetes")
        print("3. Solicitudes de cancelación")
        print("4. Cerrar sesión")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            menuDestinos()

        elif opcion == "2":
            menuPaquetes()

        elif opcion == "3":
            menuReservas()

        elif opcion == "4":
            print("Sesión cerrada")
            break

        else:
            print("Opción no válida")


# MOSTRAR DESTINOS (se usa en varios submenús)
# round() redondea los montos al mostrarlos (ej. 40000.0 -> 40000).
# En la BD y en los model siguen guardados como float.
# Las fechas se muestran con strftime("%d-%m-%Y") (día-mes-año);
# en MySQL siguen guardadas como DATE (año-mes-día).
def mostrarDestinos():

    destinos = listarDestinos()

    print("\n------ LISTADO DE DESTINOS ------")

    for d in destinos:
        print("--------------------------")
        print("ID:", d["id_destino"])
        print("Nombre:", d["nombre"])
        print("Descripción:", d["descripcion"])
        print("Costo:", round(d["costo"]))


# MOSTRAR PAQUETES (se usa en varios submenús)
def mostrarPaquetes():

    paquetes = listarPaquetes()

    print("\n------ LISTADO DE PAQUETES ------")

    for p in paquetes:
        print("--------------------------")
        print("ID:", p["id_paquete"])
        print("Nombre:", p["nombre"])
        print("Fechas:", p["fecha_inicio"].strftime("%d-%m-%Y"), "a", p["fecha_fin"].strftime("%d-%m-%Y"))
        print("Cupos:", p["cupos"])
        print("Costo por persona:", round(p["costo_por_persona"]))


# PEDIR DATOS DE UN DESTINO (para agregar y editar)
# Devuelve un Destino, o None si algún dato no es válido.
def pedirDestino():

    nombre = input("Nombre: ").strip()
    descripcion = input("Descripción: ").strip()
    costo = float(input("Costo por persona: "))

    if nombre == "" or descripcion == "":
        print("Nombre y descripción son obligatorios")
        return None

    if costo <= 0:
        print("El costo debe ser mayor que 0")
        return None

    return Destino(nombre, descripcion, costo)


# PEDIR DATOS DE UN PAQUETE (para agregar y editar)
# Devuelve un PaqueteTuristico, o None si algún dato no es válido.
def pedirPaquete():

    nombre = input("Nombre: ").strip()

    # strptime lee la fecha en formato día-mes-año y da ValueError si no es válida.
    # .date() deja solo la fecha (sin hora), que es lo que se guarda en MySQL.
    fechaInicio = datetime.strptime(input("Fecha inicio (DD-MM-AAAA): "), "%d-%m-%Y").date()
    fechaFin = datetime.strptime(input("Fecha fin (DD-MM-AAAA): "), "%d-%m-%Y").date()
    cupos = int(input("Cupos: "))

    if nombre == "":
        print("El nombre es obligatorio")
        return None

    if fechaFin < fechaInicio:
        print("La fecha de fin no puede ser antes que la de inicio")
        return None

    if cupos < 0:
        print("Los cupos no pueden ser negativos")
        return None

    return PaqueteTuristico(nombre, fechaInicio, fechaFin, cupos)


# SUBMENÚ DESTINOS
def menuDestinos():
    while True:

        print("\n------ DESTINOS ------")
        print("1. Agregar destino")
        print("2. Listar destinos")
        print("3. Editar destino")
        print("4. Eliminar destino")
        print("5. Volver")

        opcion = input("Seleccione una opción: ")

        # Si se escribe letra donde va un número, int()/float() dan ValueError
        try:

            # AGREGAR
            if opcion == "1":

                destino = pedirDestino()

                if destino is not None:
                    agregarDestino(destino)

            # LISTAR
            elif opcion == "2":

                mostrarDestinos()

            # EDITAR
            elif opcion == "3":

                # Primero se listan los destinos para saber cuál editar
                mostrarDestinos()

                id = int(input("Ingrese ID del destino: "))

                destino = pedirDestino()

                if destino is not None:
                    editarDestino(id, destino)

            # ELIMINAR
            elif opcion == "4":

                # Primero se listan los destinos para saber cuál eliminar
                mostrarDestinos()

                id = int(input("Ingrese ID del destino a eliminar: "))

                eliminarDestino(id)

            # VOLVER
            elif opcion == "5":
                break

            else:
                print("Opción no válida")

        except ValueError:
            print("Dato no válido, intente de nuevo")


# SUBMENÚ PAQUETES
def menuPaquetes():
    while True:

        print("\n------ PAQUETES ------")
        print("1. Agregar paquete")
        print("2. Listar paquetes")
        print("3. Editar paquete")
        print("4. Eliminar paquete")
        print("5. Asignar destino a un paquete")
        print("6. Quitar destino de un paquete")
        print("7. Volver")

        opcion = input("Seleccione una opción: ")

        try:

            # AGREGAR
            if opcion == "1":

                paquete = pedirPaquete()

                if paquete is not None:

                    mostrarDestinos()

                    texto = input("IDs de los destinos separados por coma (ej: 1,3): ")

                    idDestino = []
                    for parte in texto.split(","):
                        idDestino.append(int(parte))

                    agregarPaquete(paquete, idDestino)

            # LISTAR
            elif opcion == "2":

                mostrarPaquetes()

            # EDITAR
            elif opcion == "3":

                # Primero se listan los paquetes para saber cuál editar
                mostrarPaquetes()

                id = int(input("Ingrese ID del paquete: "))

                paquete = pedirPaquete()

                if paquete is not None:
                    editarPaquete(id, paquete)

            # ELIMINAR
            elif opcion == "4":

                # Primero se listan los paquetes para saber cuál eliminar
                mostrarPaquetes()

                id = int(input("Ingrese ID del paquete a eliminar: "))

                eliminarPaquete(id)

            # ASIGNAR DESTINO
            elif opcion == "5":

                mostrarPaquetes()
                idPaquete = int(input("ID del paquete: "))

                mostrarDestinos()
                idDestino = int(input("ID del destino a asignar: "))

                asignarDestino(idPaquete, idDestino)

            # QUITAR DESTINO
            elif opcion == "6":

                mostrarPaquetes()
                idPaquete = int(input("ID del paquete: "))

                # Se muestran solo los destinos que tiene ese paquete
                print("\n------ DESTINOS DEL PAQUETE ------")
                for d in listarDestinosPaquete(idPaquete):
                    print("ID:", d["id_destino"], "-", d["nombre"])

                idDestino = int(input("ID del destino a quitar: "))

                quitarDestino(idPaquete, idDestino)

            # VOLVER
            elif opcion == "7":
                break

            else:
                print("Opción no válida")

        except ValueError:
            print("Dato no válido, intente de nuevo")


# MOSTRAR SOLICITUDES DE CANCELACIÓN (se usa en ver, aprobar y rechazar)
def mostrarSolicitudes():

    solicitudes = listarSolicitudes()

    print("\n------ SOLICITUDES ------")

    if len(solicitudes) == 0:
        print("No hay solicitudes pendientes")

    for s in solicitudes:
        print("--------------------------")
        print("ID reserva:", s["id_reserva"])
        print("ID usuario:", s["id_usuario"])
        print("ID paquete:", s["id_paquete"])
        print("Personas:", s["cantidad_personas"])
        print("Total:", round(s["total"]))


# SUBMENÚ SOLICITUDES DE CANCELACIÓN
def menuReservas():
    while True:

        print("\n------ SOLICITUDES DE CANCELACIÓN ------")
        print("1. Ver solicitudes")
        print("2. Aprobar cancelación")
        print("3. Rechazar cancelación")
        print("4. Volver")

        opcion = input("Seleccione una opción: ")

        try:

            # VER SOLICITUDES
            if opcion == "1":

                mostrarSolicitudes()

            # APROBAR
            elif opcion == "2":

                mostrarSolicitudes()

                id = int(input("ID de la reserva a cancelar: "))

                aprobarCancelacion(id)

            # RECHAZAR
            elif opcion == "3":

                mostrarSolicitudes()

                id = int(input("ID de la reserva: "))

                rechazarCancelacion(id)

            # VOLVER
            elif opcion == "4":
                break

            else:
                print("Opción no válida")

        except ValueError:
            print("Dato no válido, intente de nuevo")


# MOSTRAR HISTORIAL DEL CLIENTE (se usa en "Ver mi historial" y "Solicitar cancelación")
def mostrarHistorial(idUsuario):

    reservas = historialCliente(idUsuario)

    print("\n------ MI HISTORIAL ------")

    if len(reservas) == 0:
        print("No tiene reservas")

    for r in reservas:
        print("--------------------------")
        print("ID reserva:", r["id_reserva"])
        print("ID paquete:", r["id_paquete"])
        print("Fecha:", r["fecha_reserva"].strftime("%d-%m-%Y"))
        print("Personas:", r["cantidad_personas"])
        print("Total:", round(r["total"]))
        print("Estado:", r["estado"])


# MENÚ CLIENTE
# idUsuario llega aparte porque el model Usuario no tiene id.
def menuCliente(idUsuario, usuario):
    while True:

        print("\n------ MENÚ CLIENTE ------")
        print("Usuario:", usuario.getNombre(), usuario.getApellido())
        print("1. Ver paquetes")
        print("2. Reservar paquete")
        print("3. Ver mi historial")
        print("4. Solicitar cancelación")
        print("5. Cerrar sesión")

        opcion = input("Seleccione una opción: ")

        try:

            # VER PAQUETES
            if opcion == "1":

                paquetes = listarPaquetes()

                print("\n------ PAQUETES DISPONIBLES ------")

                for p in paquetes:
                    print("--------------------------")
                    print("ID:", p["id_paquete"])
                    print("Nombre:", p["nombre"])
                    print("Fechas:", p["fecha_inicio"].strftime("%d-%m-%Y"), "a", p["fecha_fin"].strftime("%d-%m-%Y"))
                    print("Cupos:", p["cupos"])
                    print("Costo por persona:", round(p["costo_por_persona"]))

                    print("Destinos:")
                    for d in listarDestinosPaquete(p["id_paquete"]):
                        print("  -", d["nombre"])

            # RESERVAR
            elif opcion == "2":

                # Primero se muestran los paquetes con su ID para que el cliente elija
                mostrarPaquetes()

                idPaquete = int(input("ID del paquete: "))
                cantidad = int(input("Cantidad de personas: "))

                if cantidad <= 0:
                    print("La cantidad debe ser mayor que 0")
                else:
                    # Se busca el paquete elegido en la lista (ya trae su costo por persona)
                    paqueteElegido = None
                    for p in listarPaquetes():
                        if p["id_paquete"] == idPaquete:
                            paqueteElegido = p

                    if paqueteElegido is None:
                        print("No se encontró el paquete")
                    else:
                        # El total lo calcula el model Reserva: costo por persona x personas
                        reserva = Reserva(date.today(), cantidad, 0, "confirmada")
                        total = reserva.calcularTotal(paqueteElegido["costo_por_persona"])

                        # Paso "¿Confirma la reserva?" del BPMN: solo se guarda si responde s
                        print("Paquete:", paqueteElegido["nombre"])
                        print("Personas:", cantidad)
                        print("Total a pagar: $", round(total))

                        confirma = input("¿Confirma la reserva? (s/n): ").strip().lower()

                        if confirma == "s":
                            reservarPaquete(idUsuario, idPaquete, reserva)
                        else:
                            print("Reserva cancelada")

            # HISTORIAL
            elif opcion == "3":

                mostrarHistorial(idUsuario)

            # SOLICITAR CANCELACIÓN
            elif opcion == "4":

                # Primero se muestran sus reservas con su ID para que elija cuál cancelar
                mostrarHistorial(idUsuario)

                idReserva = int(input("ID de la reserva a cancelar: "))

                solicitarCancelacion(idReserva, idUsuario)

            # CERRAR SESIÓN
            elif opcion == "5":
                print("Sesión cerrada")
                break

            else:
                print("Opción no válida")

        except ValueError:
            print("Dato no válido, intente de nuevo")


# MENÚ PRINCIPAL (registrarse, iniciar sesión o salir)
def menuPrincipal():
    while True:

        print("\n------ VIAJES AVENTURA ------")
        print("1. Registrarse")
        print("2. Iniciar sesión")
        print("3. Salir")

        opcion = input("Seleccione una opción: ")

        # REGISTRARSE (siempre como cliente)
        if opcion == "1":

            nombre = input("Ingrese nombre: ").strip()
            apellido = input("Ingrese apellido: ").strip()
            correo = input("Ingrese correo: ").strip().lower()

            # getpass no muestra la contraseña en pantalla mientras se escribe
            contrasena = getpass("Ingrese contraseña (mínimo 8 caracteres): ")

            if nombre == "" or apellido == "" or correo == "":
                print("Nombre, apellido y correo son obligatorios")
            elif "@" not in correo:
                print("El correo no es válido")
            else:
                usuario = Usuario(nombre, apellido, correo, "cliente")
                agregarUsuario(usuario, contrasena)

        # INICIAR SESIÓN
        elif opcion == "2":

            correo = input("Correo: ").strip().lower()
            contrasena = getpass("Contraseña: ")

            resultado = iniciarSesion(correo, contrasena)

            if resultado is not None:
                idUsuario, usuario = resultado

                # Según el rol se abre un menú u otro
                if usuario.esAdministrador():
                    menuAdmin(usuario)
                else:
                    menuCliente(idUsuario, usuario)

        # SALIR
        elif opcion == "3":
            print("Hasta pronto!")
            break

        else:
            print("Opción no válida")


# INICIO DEL PROGRAMA
menuPrincipal()
