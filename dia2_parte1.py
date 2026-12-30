
# lee los datosz de el archivo
with open("dia2.txt", "r") as archivo:
    programa = archivo.read().strip()

# guarda los colores en variable
colores = "roygbv"

# El robot empieza en rojo
posicion_actual = 0

# Distancia total recorrida
distancia_total = 0

# Recorrer todas las instrucciones
for instruccion in programa:

    # Buscar la posición del color indicado
    posicion_destino = colores.index(instruccion)

    # Calcular cuánto debe avanzar
    distancia = (posicion_destino - posicion_actual) % 6

    # Si es el mismo color, debe dar una vuelta completa
    if distancia == 0:
        distancia = 6

    # Acumular la distancia
    distancia_total += distancia

    # Actualizar la posicion del robot
    posicion_actual = posicion_destino

# Mostrar el resultado
print("Distancia total:", distancia_total)
