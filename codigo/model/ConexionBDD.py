import os
from getpass import getpass

import mysql.connector


# Los datos de conexión NO van escritos en el código (pauta: proteger credenciales).
# Se leen de variables de entorno; si no existen, se usan valores por defecto
# que no son secretos (los de AppServ en este computador).
HOST = os.environ.get("VIAJES_BD_HOST", "localhost")
USUARIO = os.environ.get("VIAJES_BD_USUARIO", "root")
NOMBRE_BD = os.environ.get("VIAJES_BD_NOMBRE", "viajes_bd")

# La contraseña se guarda aquí la primera vez que se pide,
# para no preguntarla en cada consulta.
contrasenaBD = os.environ.get("VIAJES_BD_CONTRASENA")


def ConexionBDD():
    global contrasenaBD

    # Si no hay variable de entorno, se pide una sola vez sin mostrarla en pantalla
    if contrasenaBD is None:
        contrasenaBD = getpass("Contraseña de MySQL: ")

    try:
        conexion = mysql.connector.connect(
            host=HOST,
            user=USUARIO,
            password=contrasenaBD,
            database=NOMBRE_BD
        )

        if conexion.is_connected():
            print("Conexión a la base de datos exitosa")
            return conexion

    except mysql.connector.Error as error:
        print("Error al conectar con MySQL:", error)
        # Si la contraseña estaba mala, se vuelve a pedir en la próxima conexión
        contrasenaBD = None
        return None
