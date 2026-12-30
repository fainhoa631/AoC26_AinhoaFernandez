
# Leer los nnumeros abriendo el archivo 
with open("dia1.txt", "r") as archivo:
    numeros = [int(linea.strip()) for linea in archivo if linea.strip()]

# cuenta las veces que aparezca
frecuencias = {}

#encuentra lows numeros y los añade al diccionario
for numero in numeros:
    if numero in frecuencias:
        frecuencias[numero] += 1
    else:
        frecuencias[numero] = 1

# busca los tres numeros mas frecuentes
primero = (0, 0)
segundo = (0, 0)
tercero = (0, 0)

for numero in frecuencias:
    cantidad = frecuencias[numero]

    if cantidad > primero[1]:
        tercero = segundo
        segundo = primero
        primero = (numero, cantidad)

    elif cantidad > segundo[1]:
        tercero = segundo
        segundo = (numero, cantidad)

    elif cantidad > tercero[1]:
        tercero = (numero, cantidad)

# se multiplican los tres numeros mas repetidos para obtener el resultado
resultado = primero[0] * segundo[0] * tercero[0]

print("Tres IDs que mas se repiten:", primero[0], segundo[0], tercero[0])
print("Resultado:", resultado)
