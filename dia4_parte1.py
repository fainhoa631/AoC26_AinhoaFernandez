
# se lel el archivo
archivo = open("dia4.txt", "r")
codigos = archivo.readlines()
archivo.close()

total = 0

# recorremos todos los codigos
for codigo in codigos:

    codigo = codigo.strip()

    # preuba diferentes tamaños
    for tamaño in range(1, len(codigo) + 1):

        sirve = True

        # se compruebaa los colores que se repiten
        for posicion in range(tamaño):

            color = "?"

            for i in range(posicion, len(codigo), tamaño):

                if codigo[i] != "?":

                    if color == "?":
                        color = codigo[i]

                    elif codigo[i] != color:
                        sirve = False

        # si funciona sumamos el tamaño y pasamos al siguiente
        if sirve:
            total = total + tamaño
            break

print("Numero total de instrucciones:", total)
