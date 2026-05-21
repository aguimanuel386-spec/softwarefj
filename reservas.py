from excepciones import ReservaError


# =====================================
# CLASE RESERVA
# =====================================

class Reserva:

    def __init__(self, cliente, servicio, horas):

        if horas <= 0:
            raise ReservaError("Las horas deben ser mayores a cero")

        self.cliente = cliente
        self.servicio = servicio
        self.horas = horas
        self.estado = "Pendiente"

    def confirmar(self):
        self.estado = "Confirmada"

    def cancelar(self):
        self.estado = "Cancelada"

    def procesar(self):

        try:
            costo = self.servicio.calcular_costo(self.horas)

            if costo <= 0:
                raise ReservaError("Costo inválido")

            self.confirmar()

            return costo

        except Exception as e:
            raise ReservaError("Error procesando la reserva") from e