
colores = "roygbv"

# leemos el archivo txt
archivo = open("dia2.txt", "r")
programa = archivo.read().strip()
archivo.close()

# contamos cuantas veces aparece cada color
cantidades = []

for color in colores:
    cantidades.append(programa.count(color))

posicion = 0
distancia_total = 0

# repetimos hasta gastar todas las instruciones
while sum(cantidades) > 0:

    mejor_distancia = -1
    mejor_color = -1

    # buscamos el color que mas distancia nos deja recorrer
    for i in range(6):

        if cantidades[i] > 0:

            distancia = (i - posicion) % 6

            if distancia == 0:
                distancia = 6

            if distancia > mejor_distancia:
                mejor_distancia = distancia
                mejor_color = i

    # sumamos la distancia y actualizamos la posicion
    distancia_total = distancia_total + mejor_distancia
    posicion = mejor_color

    # quitamos una instrucion del color que hemos usado
    cantidades[mejor_color] = cantidades[mejor_color] - 1

print("La distancia total es:", distancia_total)
