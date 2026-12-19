class Reserva:


    #Constructor 
 
    def __init__(self, fechaReserva, cantidadPersonas, total, estado):
        self.__fechaReserva = fechaReserva
        self.__cantidadPersonas = cantidadPersonas
        self.__total = total
        self.__estado = estado

    #Getter

    def getFechaReserva(self):
        return self.__fechaReserva

    def getCantidadPersonas(self):
        return self.__cantidadPersonas

    def getTotal(self):
        return self.__total

    def getEstado(self):
        return self.__estado

    #Setter

    def setFechaReserva(self, fechaReserva):
        self.__fechaReserva = fechaReserva

    def setCantidadPersonas(self, cantidadPersonas):
        self.__cantidadPersonas = cantidadPersonas

    def setTotal(self, total):
        self.__total = total

    def setEstado(self, estado):
        self.__estado = estado

    #Métodos
    # Total = costo del paquete por persona x cantidad de personas
    def calcularTotal(self, costoPaquete):
        self.__total = costoPaquete * self.__cantidadPersonas
        return self.__total

    def solicitarCancelacion(self):
        self.__estado = "cancelacion_solicitada"

    def cancelar(self):
        self.__estado = "cancelada"

    def rechazarCancelacion(self):
        self.__estado = "confirmada"

    def estaConfirmada(self):
        return self.__estado == "confirmada"

    def __str__(self):
        return (f"Personas: {self.__cantidadPersonas} | "
                f"Total: ${self.__total} | "
                f"Estado: {self.__estado}")
