import bcrypt

# Convierte la contraseña en un hash bcrypt (cada vez da un hash distinto porque lleva sal)
def hashearContrasena(contrasena):
    if len(contrasena) < 8:
        raise ValueError("La contraseña debe tener al menos 8 caracteres.")
    return bcrypt.hashpw(contrasena.encode("utf-8"), bcrypt.gensalt())

# Compara la contraseña escrita con el hash guardado en la BD
def verificarContrasena(contrasena, hashGuardado):
    if not contrasena or not hashGuardado:
        return False
    return bcrypt.checkpw(contrasena.encode("utf-8"), bytes(hashGuardado))
