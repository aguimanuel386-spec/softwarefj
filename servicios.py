from abc import ABC, abstractmethod
from excepciones import ServicioError


# =====================================
# CLASE ABSTRACTA SERVICIO
# =====================================

class Servicio(ABC):

    def __init__(self, nombre, tarifa):
        self.nombre = nombre
        self.tarifa = tarifa

        if tarifa <= 0:
            raise ServicioError("La tarifa debe ser positiva")

    @abstractmethod
    def calcular_costo(self, horas):
        pass

    @abstractmethod
    def descripcion(self):
        pass


# =====================================
# SERVICIO DE SALAS
# =====================================

class ReservaSala(Servicio):

    def calcular_costo(self, horas, descuento=0):
        total = self.tarifa * horas
        return total - descuento

    def descripcion(self):
        return f"Reserva de sala con tarifa {self.tarifa}"


# =====================================
# ALQUILER DE EQUIPOS
# =====================================

class AlquilerEquipo(Servicio):

    def calcular_costo(self, horas, impuesto=0.19):
        subtotal = self.tarifa * horas
        return subtotal + (subtotal * impuesto)

    def descripcion(self):
        return f"Alquiler de equipos con tarifa {self.tarifa}"


# =====================================
# ASESORIAS ESPECIALIZADAS
# =====================================

class Asesoria(Servicio):

    def calcular_costo(self, horas, extra=0):
        return (self.tarifa * horas) + extra

    def descripcion(self):
        return f"Asesoría especializada con tarifa {self.tarifa}"