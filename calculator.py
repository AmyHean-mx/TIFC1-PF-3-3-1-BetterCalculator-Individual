def isitaninteger(numero):
    return numero == int(numero)

def isiteven(numero):
    if not isitaninteger(numero):
        return False
    return numero % 2 == 0

def addmultiplenumbers(lista):
    suma = 0
    for numero in lista:
        suma += numero
    return suma

def multiplymultiplenumbers(lista):
    producto = 1
    for numero in lista:
        producto *= numero
    return producto

def main():
    print("Iniciando la calculadora...")
    
    # Ejemplo de uso de las funciones
    print(f"¿7.0 es un número entero? {isitaninteger(7.0)}")
    print(f"¿7.5 es un número entero? {isitaninteger(7.5)}")
    print(f"¿4 es un número par? {isiteven(4)}")
    print(f"¿5 es un número par? {isiteven(5)}")
    print(f"¿4.5 es un número par? {isiteven(4.5)}")

    lista_a_sumar = [1, 2, 3, 4, 5]
    print(f"La suma de {lista_a_sumar} es {addmultiplenumbers(lista_a_sumar)}")

    lista_a_multiplicar = [2, 3, 4]
    print(f"La multiplicación de {lista_a_multiplicar} es {multiplymultiplenumbers(lista_a_multiplicar)}")


if __name__ == "__main__":
    main()