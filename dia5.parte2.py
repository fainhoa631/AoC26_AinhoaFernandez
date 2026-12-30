
# funcion para pulsar el boton
def pulsar(valor, boton):

    # cambiar un digito por otro
    if "->" in boton:
        numeros = boton[1:-1].split("->")
        nuevo = str(valor).replace(numeros[0], numeros[1])
        nuevo = int(nuevo)

    # añade un numero
    elif boton.startswith("[") and boton[1].isdigit():
        numero = boton[1:-1]

        if valor == 0:
            nuevo = int(numero)
        else:
            nuevo = int(str(valor) + numero)

    # multiplicar
    elif boton.startswith("[*"):
        numero = int(boton[2:-1])
        nuevo = valor * numero

    # dividir
    elif boton.startswith("[/"):
        numero = int(boton[2:-1])
        nuevo = valor // numero

    # pasar a octal
    elif boton == "[oct]":
        nuevo = int(oct(valor)[2:])

    # borrar el ultimo digito
    elif boton == "[bksp]":
        texto = str(valor)[:-1]

        if texto == "":
            nuevo = 0
        else:
            nuevo = int(texto)

    else:
        nuevo = valor

    # si tiene mas de cuatro cifras no cambia el valor
    if nuevo > 9999:
        return valor
    else:
        return nuevo


# se lee el arvhivo
archivo = open("dia5.txt", "r")
botones = archivo.read().split()
archivo.close()

# guardamos los numeros que podemos conseguir
numeros = {0}

# lista de numeros que tenemos que comprobar
pendientes = [0]

# probamos hasta que no queden numeros nuevos
posicion = 0

while posicion < len(pendientes):

    valor = pendientes[posicion]

    # probamos todos los botones
    for boton in botones:

        nuevo = pulsar(valor, boton)

        # guardamos los numeros que no teniamos
        if nuevo not in numeros:
            numeros.add(nuevo)
            pendientes.append(nuevo)

    posicion = posicion + 1

# y se suman todos lso numeros diferentes
total = sum(numeros)

print("Suma total:", total)
