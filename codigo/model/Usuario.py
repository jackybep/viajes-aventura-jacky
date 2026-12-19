class Usuario:


    #Constructor + Atributos

    def __init__(self, nombre, apellido, correo,rol):
        self.__nombre = nombre
        self.__apellido = apellido
        self.__correo = correo
        self.__rol = rol

    #Getter
    def getNombre(self):
        return self.__nombre

    def getApellido(self):
        return self.__apellido

    def getCorreo(self):
        return self.__correo


    def getRol(self):
        return self.__rol

    #Setter

    def setNombre(self, nombre):
        self.__nombre = nombre

    def setApellido(self, apellido):
        self.__apellido = apellido

    def setCorreo(self, correo):
        self.__correo = correo

    def setRol(self, rol):
        self.__rol = rol

    #Métodos
    def esAdministrador(self):
        return self.__rol == "administrador"

    def esCliente(self):
        return self.__rol == "cliente"


    def __str__(self):
        return (f"Nombre: {self.__nombre} {self.__apellido} | "
                f"Correo: {self.__correo} | "
                f"Rol: {self.__rol}")
