class Destino:
    #Constructor 
    def __init__(self, nombre, descripcion, costo):
        
        self.__nombre = nombre
        self.__descripcion = descripcion
        self.__costo = costo

    #Getter

    def getNombre(self):
        return self.__nombre

    def getDescripcion(self):
        return self.__descripcion

    def getCosto(self):
        return self.__costo

    #Setter

    def setNombre(self, nombre):
        self.__nombre = nombre

    def setDescripcion(self, descripcion):
        self.__descripcion = descripcion

    def setCosto(self, costo):
        self.__costo = costo

    def __str__(self):
        return (
                f"Nombre: {self.__nombre} | "
                f"Costo: ${self.__costo} | "
                f"Descripción: {self.__descripcion}")
