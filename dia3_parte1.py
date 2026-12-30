
# leemos el archivo
archivo = open("dia3.txt", "r")
mapa = archivo.readlines()
archivo.close()

# quitamos los saltos de linea
for i in range(len(mapa)):
    mapa[i] = mapa[i].strip()

filas = len(mapa)
columnas = len(mapa[0])

cuadrados = 0

# recorremos todas las posiciones del mapa
for fila in range(filas):
    for columna in range(columnas):

        # comprobamos si hay un arbol en la esquina superior izquierda
        if mapa[fila][columna] == "#":

            # se prueba que hay diferentes tamaños de cuadrados
            for tamaño in range(1, min(filas - fila, columnas - columna)):

                if (mapa[fila][columna + tamaño] == "#" and
                    mapa[fila + tamaño][columna] == "#" and
                    mapa[fila + tamaño][columna + tamaño] == "#"):

                    cuadrados = cuadrados + 1

print("Numero de cuadrados:", cuadrados)
