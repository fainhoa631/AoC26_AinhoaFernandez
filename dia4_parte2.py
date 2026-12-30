
# se lee el archivp para junttarlo en lin eas
archivo = open("dia4.txt", "r")
lineas = archivo.readlines()
archivo.close()

codigo = ""

for linea in lineas:
    codigo = codigo + linea.strip()

# se prueba diferentes tamañss de instrucciones
for tamaño in range(1, len(codigo) + 1):

    instrucciones = ["?"] * tamaño
    sirve = True

    # comprobamos si se puede repetir el mismotamaño
    for i in range(len(codigo)):

        color = codigo[i]
        posicion = i % tamaño

        if color != "?":

            if instrucciones[posicion] == "?":
                instrucciones[posicion] = color

            elif instrucciones[posicion] != color:
                sirve = False
                break

    # si funciona es el muninmo 
    if sirve:
        print("Numero minimo de instrucciones:", tamaño)
        break
