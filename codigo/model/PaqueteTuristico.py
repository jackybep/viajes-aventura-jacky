class PaqueteTuristico:


    #Constructor 
    
    def __init__(self, nombre, fechaInicio, fechaFin, cupos):
  
        self.__nombre = nombre
        self.__fechaInicio = fechaInicio
        self.__fechaFin = fechaFin
        self.__cupos = cupos
        self.__destinos = []

    #Getter


    def getNombre(self):
        return self.__nombre

    def getFechaInicio(self):
        return self.__fechaInicio

    def getFechaFin(self):
        return self.__fechaFin

    def getCupos(self):
        return self.__cupos

    def getDestinos(self):
        return self.__destinos

    #Setter


    def setNombre(self, nombre):
        self.__nombre = nombre

    def setFechaInicio(self, fechaInicio):
        self.__fechaInicio = fechaInicio

    def setFechaFin(self, fechaFin):
        self.__fechaFin = fechaFin

    def setCupos(self, cupos):
        self.__cupos = cupos

    #Métodos
    def agregarDestino(self, destino):
        self.__destinos.append(destino)

    def quitarDestino(self, destino):
        self.__destinos.remove(destino)

    # Costo por persona = suma de los costos de sus destinos
    def calcularCostoTotal(self):
        total = 0
        for destino in self.__destinos:
            total = total + float(destino.getCosto())
        return total

    def tieneCupos(self, cantidad):
        return self.__cupos >= cantidad

    def descontarCupos(self, cantidad):
        self.__cupos = self.__cupos - cantidad

    def liberarCupos(self, cantidad):
        self.__cupos = self.__cupos + cantidad

    def __str__(self):
        return (f"Nombre: {self.__nombre} | "
                f"Fechas: {self.__fechaInicio} a {self.__fechaFin} | "
                f"Cupos: {self.__cupos} | "
                f"Costo por persona: ${self.calcularCostoTotal()}")
