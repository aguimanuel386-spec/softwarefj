from entidades import Cliente
from servicios import ReservaSala
from servicios import AlquilerEquipo
from servicios import Asesoria
from reservas import Reserva
from excepciones import ClienteError
from excepciones import ServicioError
from excepciones import ReservaError


# =====================================
# ARCHIVO LOGS
# =====================================

def registrar_log(mensaje):
    with open("logs.txt", "a", encoding="utf-8") as archivo:
        archivo.write(mensaje + "\n")


# =====================================
# LISTAS DEL SISTEMA
# =====================================

clientes = []
servicios = []
reservas = []


# =====================================
# SIMULACIONES DEL SISTEMA
# =====================================

print("\n===== SISTEMA SOFTWARE FJ =====\n")


# =====================================
# OPERACION 1
# CLIENTE VALIDO
# =====================================

try:
    cliente1 = Cliente("Johan Aguirre", "123456", "johan@gmail.com")
    clientes.append(cliente1)
    print(cliente1.mostrar_datos())

except ClienteError as e:
    registrar_log(f"Error cliente: {e}")


# =====================================
# OPERACION 2
# CLIENTE INVALIDO
# =====================================

try:
    cliente2 = Cliente("", "12", "correo")
    clientes.append(cliente2)

except ClienteError as e:
    print(f"Error detectado: {e}")
    registrar_log(f"Error cliente inválido: {e}")


# =====================================
# OPERACION 3
# SERVICIO SALA
# =====================================

try:
    sala = ReservaSala("Sala VIP", 50000)
    servicios.append(sala)
    print(sala.descripcion())

except ServicioError as e:
    registrar_log(f"Error servicio: {e}")


# =====================================
# OPERACION 4
# SERVICIO INVALIDO
# =====================================

try:
    equipo = AlquilerEquipo("Computador", -100)
    servicios.append(equipo)

except ServicioError as e:
    print(f"Error detectado: {e}")
    registrar_log(f"Error servicio inválido: {e}")


# =====================================
# OPERACION 5
# ASESORIA
# =====================================

try:
    asesoria = Asesoria("Python Avanzado", 80000)
    servicios.append(asesoria)
    print(asesoria.descripcion())

except ServicioError as e:
    registrar_log(f"Error asesoría: {e}")


# =====================================
# OPERACION 6
# RESERVA VALIDA
# =====================================

try:
    reserva1 = Reserva(cliente1, sala, 4)
    costo = reserva1.procesar()
    reservas.append(reserva1)

    print(f"Reserva exitosa. Costo: {costo}")

except ReservaError as e:
    print(f"Error reserva: {e}")
    registrar_log(f"Error reserva: {e}")


# =====================================
# OPERACION 7
# RESERVA INVALIDA
# =====================================

try:
    reserva2 = Reserva(cliente1, asesoria, -3)
    reservas.append(reserva2)

except ReservaError as e:
    print(f"Error detectado: {e}")
    registrar_log(f"Reserva inválida: {e}")


# =====================================
# OPERACION 8
# METODO SOBRECARGADO
# =====================================

try:
    costo_equipo = sala.calcular_costo(5, 10000)
    print(f"Costo con descuento: {costo_equipo}")

except Exception as e:
    registrar_log(f"Error cálculo: {e}")


# =====================================
# OPERACION 9
# TRY - EXCEPT - ELSE
# =====================================

try:
    resultado = asesoria.calcular_costo(2, 30000)

except Exception as e:
    print(e)

else:
    print(f"Costo asesoría: {resultado}")

finally:
    print("Proceso finalizado")


# =====================================
# OPERACION 10
# CANCELACION
# =====================================

try:
    reserva1.cancelar()
    print(f"Estado reserva: {reserva1.estado}")

except Exception as e:
    registrar_log(f"Error cancelación: {e}")


print("\nSistema ejecutado correctamente")