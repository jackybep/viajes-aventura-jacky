from model.ConexionBDD import ConexionBDD
from model.Seguridad import hashearContrasena, verificarContrasena
from model.Usuario import Usuario
import mysql.connector


# AGREGAR USUARIO
# La contraseña no está en el model Usuario: llega aparte y se guarda solo su hash bcrypt.
def agregarUsuario(usuario, contrasena):

    conexion = ConexionBDD()

    if conexion is None:
        return False

    cursor = conexion.cursor()

    try:
        # hashearContrasena lanza ValueError si tiene menos de 8 caracteres
        hashContrasena = hashearContrasena(contrasena)

        # Revisar con un SELECT que el correo no esté registrado
        sql = "SELECT COUNT(*) FROM usuario WHERE correo = %s"
        cursor.execute(sql, (usuario.getCorreo(),))
        cantidad = cursor.fetchone()[0]

        if cantidad > 0:
            print("Ese correo ya está registrado")
            return False

        sql = """
            INSERT INTO usuario (nombre, apellido, correo, hash_contrasena, rol)
            VALUES (%s, %s, %s, %s, %s)
        """

        valores = (
            usuario.getNombre(),
            usuario.getApellido(),
            usuario.getCorreo(),
            hashContrasena,
            usuario.getRol()
        )

        cursor.execute(sql, valores)
        conexion.commit()

        print("Usuario agregado correctamente")
        return True

    except ValueError as error:
        print("Error al agregar usuario:", error)
        return False

    except mysql.connector.Error as error:
        print("Error al agregar usuario:", error)
        conexion.rollback()
        return False

    finally:
        cursor.close()
        conexion.close()


# INICIAR SESIÓN
# Devuelve (idUsuario, usuario) si el correo y la contraseña son correctos, o None si no.
# El id se devuelve aparte porque el model Usuario no lleva id.
def iniciarSesion(correo, contrasena):

    conexion = ConexionBDD()

    if conexion is None:
        return None

    cursor = conexion.cursor(dictionary=True)

    try:
        sql = "SELECT * FROM usuario WHERE correo = %s"

        valores = (correo,)

        cursor.execute(sql, valores)

        fila = cursor.fetchone()

        # Mismo mensaje si no existe el correo o si la contraseña está mala,
        # así no se revela qué correos están registrados
        if fila is None or not verificarContrasena(contrasena, fila["hash_contrasena"]):
            print("Correo o contraseña incorrectos")
            return None

        usuario = Usuario(
            fila["nombre"],
            fila["apellido"],
            fila["correo"],
            fila["rol"]
        )

        print("Bienvenido/a", usuario.getNombre())
        return fila["id_usuario"], usuario

    except mysql.connector.Error as error:
        print("Error al iniciar sesión:", error)
        return None

    finally:
        cursor.close()
        conexion.close()
