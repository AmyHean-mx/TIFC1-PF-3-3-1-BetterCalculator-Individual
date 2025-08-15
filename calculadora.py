# calculadora.py
# Proyecto: Una mejor calculadora (versión fácil)
# Autor: Hugo Velasco Montenegro
# Descripción: Calculadora desde consola con funciones específicas y manejo de casos especiales.

from typing import List, Union

Number = Union[int, float]


def addmultiplenumbers(lista: List[Number]) -> Number:
    """
    Suma todos los números de una lista.
    Si la lista está vacía, regresa 0.
    """
    if not lista:
        return 0
    return sum(lista)


def multiplymultiplenumbers(lista: List[Number]) -> Number:
    """
    Multiplica todos los números de una lista.
    Si la lista está vacía, regresa 1 (elemento neutro multiplicativo).
    """
    if not lista:
        return 1
    resultado: Number = 1
    for num in lista:
        resultado *= num
    return resultado


def isiteven(numero: Number) -> bool:
    """
    Regresa True si el número es par (y entero).
    False si no.
    - Excluye bool explícitamente para evitar confusiones (True/False son ints en Python).
    """
    if isinstance(numero, bool):
        return False
    if not isinstance(numero, (int, float)):
        return False
    # Debe ser entero (7 o 7.0)
    if numero % 1 != 0:
        return False
    return int(numero) % 2 == 0


def isitaninteger(numero: Number) -> bool:
    """
    Regresa True si el número es entero (por ejemplo 7 o 7.0), False si no.
    - Excluye bool explícitamente.
    """
    if isinstance(numero, bool):
        return False
    return isinstance(numero, (int, float)) and numero % 1 == 0


def _leer_lista_numeros(prompt: str) -> List[Number]:
    """
    Lee una línea de números separados por espacio.
    Maneja vacíos y entradas no numéricas con mensajes claros.
    """
    while True:
        texto = input(prompt).strip()
        if texto == "":
            return []
        partes = texto.split()
        try:
            return [float(p) for p in partes]
        except ValueError:
            print("⚠️  Ingresa SOLO números separados por espacio. Ejemplo: 2 3.5 -7")
            # Reintenta el input


def _leer_numero(prompt: str) -> Number:
    """
    Lee un número (int o float), acepta negativos y decimales.
    Reintenta hasta que sea válido.
    """
    while True:
        texto = input(prompt).strip()
        try:
            return float(texto)
        except ValueError:
            print("⚠️  Ingresa un número válido (ej. 4, -2, 3.5).")


def main() -> None:
    """
    Función principal para interactuar con el usuario desde consola.
    """
    print("=== Bienvenido a 'Una Mejor Calculadora' ===")
    print("Opciones:")
    print("1) Sumar varios números")
    print("2) Multiplicar varios números")
    print("3) Verificar si un número es par")
    print("4) Verificar si un número es entero")
    print("5) Salir")

    while True:
        opcion = input("\nSelecciona una opción (1-5): ").strip()

        if opcion == "1":
            lista = _leer_lista_numeros("Ingresa los números separados por espacio (Enter para lista vacía): ")
            resultado = addmultiplenumbers(lista)
            print("Resultado:", resultado)

        elif opcion == "2":
            lista = _leer_lista_numeros("Ingresa los números separados por espacio (Enter para lista vacía): ")
            resultado = multiplymultiplenumbers(lista)
            print("Resultado:", resultado)

        elif opcion == "3":
            num = _leer_numero("Ingresa un número: ")
            print("Es par:", isiteven(num))

        elif opcion == "4":
            num = _leer_numero("Ingresa un número: ")
            print("Es entero:", isitaninteger(num))

        elif opcion == "5":
            print("¡Gracias por usar la calculadora!")
            break

        else:
            print("⚠️  Opción inválida. Elige un número del 1 al 5.")


if __name__ == "__main__":
    main()
