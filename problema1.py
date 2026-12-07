
# PROBLEMA 1 - FUNDAMENTOS DE PROGRAMACION
# Clasificacion del compromiso de sesiones de clientes

# Datos de cinco clientes
# Cada fila contiene: ID, duracion en segundos y cantidad de clics

sesiones = [
    [101, 240, 12],
    [102, 45, 2],
    [103, 120, 5],
    [104, 200, 6],
    [105, 80, 10]
]


# Funcion para clasificar el compromiso del cliente
def clasificar_compromiso(duracion, clics):

    if duracion > 180 and clics > 8:
        return "Alto"

    elif duracion < 60 or clics < 3:
        return "Bajo"

    else:
        return "Medio"


# Programa principal
print("==============================================")
print(" CLASIFICACION DEL COMPROMISO DE LOS CLIENTES")
print("==============================================")

# Recorrer los datos de cada cliente
for sesion in sesiones:

    id_cliente = sesion[0]
    duracion = sesion[1]
    clics = sesion[2]

    # Llamar a la funcion de clasificacion
    nivel = clasificar_compromiso(duracion, clics)

    # Mostrar los resultados
    print()
    print("Cliente:", id_cliente)
    print("Duracion:", duracion, "segundos")
    print("Cantidad de clics:", clics)
    print("Nivel de compromiso:", nivel)
    print("----------------------------------------------")

print()
print("Proceso de clasificacion finalizado.")
