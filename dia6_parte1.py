
# se lee el archivvo
archivo = open("dia6.txt", "r")
lineas = archivo.readlines()
archivo.close()

# guardamos las conexiones de cada luz
conexiones = {}

for linea in lineas:
    linea = linea.strip()

    if linea != "":
        partes = linea.split("-")
        luz = partes[0]
        vecinos = partes[1].split(",")

        if luz not in conexiones:
            conexiones[luz] = set()

        # guardamos las coneexiones de las dos luces
        for vecino in vecinos:
            conexiones[luz].add(vecino)

            if vecino not in conexiones:
                conexiones[vecino] = set()

            conexiones[vecino].add(luz)


# calculamos las distansiaa desde una esquina
def calcular_distancias(inicio):

    distancias = {inicio: 0}
    pendientes = [inicio]
    posicion = 0

    while posicion < len(pendientes):

        luz = pendientes[posicion]

        # recorremos las luces conectadas
        for vecino in conexiones[luz]:

            if vecino not in distancias:
                distancias[vecino] = distancias[luz] + 1
                pendientes.append(vecino)

        posicion = posicion + 1

    return distancias


# buscamos las cuatro esquinas
esquinas = []

for luz in conexiones:
    if len(conexiones[luz]) == 2:
        esquinas.append(luz)


# calculamos las distancias de las esquinas
distancias1 = calcular_distancias(esquinas[0])
distancias2 = calcular_distancias(esquinas[1])
distancias3 = calcular_distancias(esquinas[2])
distancias4 = calcular_distancias(esquinas[3])


# buscamos la luz que esta en el ventro
# (reconstruir las cordenadas de la cuadricula)
distancia_minima = 999999
esquina2 = ""

for esquina in esquinas:
    if esquina != esquinas[0]:
        if distancias1[esquina] < distancia_minima:
            distancia_minima = distancias1[esquina]
            esquina2 = esquina


# calculamos las distansias desde la otra esquina
distancias2 = calcular_distancias(esquina2)
tamaño = distancia_minima + 1


# calculamos las cordenadas de todas las luces
coordenadas = {}

for luz in conexiones:
    d1 = distancias1[luz]
    d2 = distancias2[luz]

    fila = (d1 + d2 - (tamaño - 1)) // 2
    columna = (d1 - d2 + (tamaño - 1)) // 2

    coordenadas[luz] = (fila, columna)


# funcion para girar y voltear la cuadricula
def orientar(fila, columna, opcion):

    if opcion == 0:
        return fila, columna
    elif opcion == 1:
        return columna, tamaño - 1 - fila
    elif opcion == 2:
        return tamaño - 1 - fila, tamaño - 1 - columna
    elif opcion == 3:
        return tamaño - 1 - columna, fila
    elif opcion == 4:
        return fila, tamaño - 1 - columna
    elif opcion == 5:
        return tamaño - 1 - columna, tamaño - 1 - fila
    elif opcion == 6:
        return tamaño - 1 - fila, columna
    elif opcion == 7:
        return columna, fila


# cordenadas que nos da el enunciado
x1, y1 = 47, 30
x2, y2 = 29, 59
x3, y3 = 56, 35


# probamos las 8 orientasiones
for opcion in range(8):

    fila, columna = coordenadas["1"]
    fila1, columna1 = orientar(fila, columna, opcion)

    # calculamos el desplazamiento
    cambio_x = x1 - fila1
    cambio_y = y1 - columna1

    # comprobamos la luz 2
    fila, columna = coordenadas["2"]
    fila2, columna2 = orientar(fila, columna, opcion)

    fila2 = fila2 + cambio_x
    columna2 = columna2 + cambio_y

    # comprobamos la luz 3
    fila, columna = coordenadas["3"]
    fila3, columna3 = orientar(fila, columna, opcion)

    fila3 = fila3 + cambio_x
    columna3 = columna3 + cambio_y

    # si las tres luces estan bien colocadas
    if (fila2 == x2 and columna2 == y2 and
        fila3 == x3 and columna3 == y3):

        # buscamos las cordenadas de la luz 2026
        fila, columna = coordenadas["2026"]
        fila2026, columna2026 = orientar(fila, columna, opcion)

        fila2026 = fila2026 + cambio_x
        columna2026 = columna2026 + cambio_y

        print("Coordenadas de la luz:")
        print(fila2026, columna2026)
        break
