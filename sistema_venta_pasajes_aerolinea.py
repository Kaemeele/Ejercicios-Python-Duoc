import random


def pedir_opcion(mensaje, opciones_validas):
    while True:
        valor = input(mensaje).strip().upper()
        if valor in opciones_validas:
            return valor
        print(f"Opción no válida. Debe ingresar una de: {', '.join(opciones_validas)}.")


# Leer las variables con validación:
destino = pedir_opcion(
    "Selecciona un destino [L] Lima, [B] Buenos Aires, [R] Río de Janeiro, [Q] Quito: ",
    ("L", "B", "R", "Q"),
)
ida_vuelta = pedir_opcion("¿Desea viajar ida y vuelta? [S/N]: ", ("S", "N"))
forma_pago = pedir_opcion(
    "Elija forma de pago [C] Crédito, [D] Débito, [E] Efectivo: ",
    ("C", "D", "E"),
)
maleta = pedir_opcion("¿Desea viajar con equipaje de cabina? [S/N]: ", ("S", "N"))

# Variables aleatorias
edad = random.randint(18, 99)
clase_vuelo = random.randint(1, 4)

# Valor base y nombre del destino
if destino == "L":
    valor_base = 30000
    nombre_destino = "Lima"
elif destino == "B":
    valor_base = 25000
    nombre_destino = "Buenos Aires"
elif destino == "R":
    valor_base = 20000
    nombre_destino = "Río de Janeiro"
else:
    valor_base = 37000
    nombre_destino = "Quito"

if ida_vuelta == "S":
    aumento_ida_por_vuelta = valor_base * 0.7
else:
    aumento_ida_por_vuelta = 0

# Aumento según la clase del pasaje
if clase_vuelo == 1:
    aumento_clase = valor_base * 0.8
    clase_nombre = "Primera clase"
elif clase_vuelo == 2:
    aumento_clase = valor_base * 0.4
    clase_nombre = "Ejecutiva"
elif clase_vuelo == 3:
    aumento_clase = valor_base * 0.07
    clase_nombre = "Económica"
else:
    aumento_clase = 0
    clase_nombre = "Turista"

# Calcular valor del pasaje
valor_pasaje = valor_base + aumento_ida_por_vuelta + aumento_clase

# Calcular descuentos
descuento_edad = valor_pasaje * 0.1 if edad > 70 else 0
descuento_pago = valor_pasaje * 0.07 if forma_pago in ("E", "D") else 0

# Recargo por maleta adicional
recargo_maleta = valor_pasaje * 0.09 if maleta == "S" else 0

# Cálculo final del monto a pagar
total_descuentos = descuento_edad + descuento_pago
total_recargos = recargo_maleta
total_pagar = valor_pasaje - total_descuentos + total_recargos

# Salida
print("\n*********** El Vuelo Alto ***********")
print(f"Destino: {nombre_destino} | Clase vuelo: {clase_nombre} ({clase_vuelo})")
print(f"Ida y vuelta: {ida_vuelta} | Edad cliente: {edad}")
print(f"Valor base: ${valor_base} | Valor pasaje: ${round(valor_pasaje)}")
print(f"Forma de pago: {forma_pago} | Maleta cabina: {maleta}")
print(f"Total descuentos: ${round(total_descuentos)} | Total recargos: ${round(total_recargos)}")
print(f"Total a pagar: ${round(total_pagar)}")
