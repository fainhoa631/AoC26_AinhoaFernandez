
# lee el archivo
archivo = open("dia3.txt", "r")
mapa = archivo.readlines()
archivo.close()

# quitamos los saltos de linea
for i in range(len(mapa)):
    mapa[i] = mapa[i].strip()

filas = len(mapa)
columnas = len(mapa[0])

# gurdamos las posiciones de los arboles
arboles = []

for fila in range(filas):
    for columna in range(columnas):
        if mapa[fila][columna] == "#":
            arboles.append((fila, columna))

# guardamos los cuadrados encontrados
cuadrados = set()

# probamos todas las parejas de arboles
for i in range(len(arboles)):
    for j in range(i + 1, len(arboles)):

        fila1 = arboles[i][0]
        columna1 = arboles[i][1]

        fila2 = arboles[j][0]
        columna2 = arboles[j][1]

        # calculamos la distancia entre los dos arboles
        df = fila2 - fila1
        dc = columna2 - columna1

        # giramos el lado 90 grados
        for signo in [1, -1]:

            nueva_fila = -dc * signo
            nueva_columna = df * signo

            # calculamos las otras dos esquinas
            fila3 = fila1 + nueva_fila
            columna3 = columna1 + nueva_columna

            fila4 = fila2 + nueva_fila
            columna4 = columna2 + nueva_columna

            # comprobamos que las esquinas estan dentro del mapa
            if (0 <= fila3 < filas and
                0 <= columna3 < columnas and
                0 <= fila4 < filas and
                0 <= columna4 < columnas):

                # comprobamos si hay arboles en las dos esquinas
                if (mapa[fila3][columna3] == "#" and
                    mapa[fila4][columna4] == "#"):

                    # guardamos el cuadrado para no contarle dos veces
                    cuadrado = tuple(sorted([
                        (fila1, columna1),
                        (fila2, columna2),
                        (fila3, columna3),
                        (fila4, columna4)
                    ]))

                    cuadrados.add(cuadrado)

print("Numero de cuadrados:", len(cuadrados))
