class PaqueteDestino:


    #Constructor + Atributos
    def __init__(self, idPaquete, idDestino):
        self.__idPaquete = idPaquete
        self.__idDestino = idDestino

    #Getter
    def getIdPaquete(self):
        return self.__idPaquete

    def getIdDestino(self):
        return self.__idDestino

    #Setter
    def setIdPaquete(self, idPaquete):
        self.__idPaquete = idPaquete

    def setIdDestino(self, idDestino):
        self.__idDestino = idDestino

    def __str__(self):
        return (f"Paquete: {self.__idPaquete} | "
                f"Destino: {self.__idDestino}")
