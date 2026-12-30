
# funcion para pulsar el boton
def pulsar(valor, boton):

    # cambiar un digito por otro
    if "->" in boton:
        numeros = boton[1:-1].split("->")
        nuevo = str(valor).replace(numeros[0], numeros[1])
        return int(nuevo)

    # añade un numero
    elif boton.startswith("[") and boton[1].isdigit():
        numero = boton[1:-1]

        if valor == 0:
            return int(numero)
        else:
            return int(str(valor) + numero)

    # multiplicar
    elif boton.startswith("[*"):
        numero = int(boton[2:-1])
        return valor * numero

    # dividir
    elif boton.startswith("[/"):
        numero = int(boton[2:-1])
        return valor // numero

    # pasar a octal
    elif boton == "[oct]":
        return int(oct(valor)[2:])

    # borrar el ultimo digito
    elif boton == "[bksp]":
        nuevo = str(valor)[:-1]

        if nuevo == "":
            return 0
        else:
            return int(nuevo)

    return valor


# se lee el arvhivo
archivo = open("dia5.txt", "r")
botones = archivo.read().split()
archivo.close()

# guardamos los numeros que podemos conseguir
numeros = {0}

# probamos con una pulsacion
for boton1 in botones:
    valor1 = pulsar(0, boton1)
    numeros.add(valor1)

    #con dos pulsaciones
    for boton2 in botones:
        valor2 = pulsar(valor1, boton2)
        numeros.add(valor2)

        # con tres pulsaciones
        for boton3 in botones:
            valor3 = pulsar(valor2, boton3)
            numeros.add(valor3)

# y se suman todos lso numeros diferentes
total = sum(numeros)

print("Suma total:", total)
