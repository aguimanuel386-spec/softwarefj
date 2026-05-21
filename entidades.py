from abc import ABC, abstractmethod
from excepciones import ClienteError


# =====================================
# CLASE ABSTRACTA PERSONA
# =====================================

class Persona(ABC):

    def __init__(self, nombre, documento):
        self.nombre = nombre
        self.documento = documento

    @abstractmethod
    def mostrar_datos(self):
        pass


# =====================================
# CLASE CLIENTE
# =====================================

class Cliente(Persona):

    def __init__(self, nombre, documento, correo):
        super().__init__(nombre, documento)

        if not nombre:
            raise ClienteError("El nombre del cliente es obligatorio")

        if len(documento) < 5:
            raise ClienteError("Documento inválido")

        if "@" not in correo:
            raise ClienteError("Correo inválido")

        self.__correo = correo

    def get_correo(self):
        return self.__correo

    def set_correo(self, nuevo_correo):
        if "@" not in nuevo_correo:
            raise ClienteError("Correo inválido")

        self.__correo = nuevo_correo

    def mostrar_datos(self):
        return f"Cliente: {self.nombre} - Documento: {self.documento}"