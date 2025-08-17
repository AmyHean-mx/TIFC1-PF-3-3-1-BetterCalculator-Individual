"""Programa principal: una calculadora simple desde consola.

Contiene las funciones que se usan en las pruebas automáticas:
- addmultiplenumbers(lista)
- multiplymultiplenumbers(lista)
- isitaninteger(numero)
- isiteven(numero)

"""

from typing import Iterable, Union

Number = Union[int, float]


def addmultiplenumbers(lista: Iterable[Number]) -> Number:
    """Suma todos los números de una lista.

    - Si la lista está vacía devuelve 0.
    - Acepta enteros y decimales, negativos o positivos.
    """
    # Convertimos a lista por si nos pasan un iterador
    nums = list(lista)
    if not nums:
        # No hay números: la suma neutra es 0
        return 0
    total = 0
    for n in nums:
        # Asumimos que los elementos son números (int/float). Si no, Python lanzará TypeError.
        total += n
    return total


def multiplymultiplenumbers(lista: Iterable[Number]) -> Number:
    """Multiplica todos los números de una lista.

    - Si la lista está vacía devuelve 0 por decisión de diseño (podríamos usar 1 como neutro,
      pero devolvemos 0 para indicar 'no hay valores para multiplicar').
    - Acepta enteros y decimales, negativos o positivos.
    """
    nums = list(lista)
    if not nums:
        # Opción: devolver 0 cuando no hay operandos
        return 0
    producto = 1
    for n in nums:
        producto *= n
    return producto


def isitaninteger(numero: Number) -> bool:
    """Devuelve True si `numero` es un entero real, por ejemplo 7 o 7.0.

    - Para int devuelve True.
    - Para float devuelve True sólo si la parte decimal es cero (7.0 -> True, 7.3 -> False).
    """
    if isinstance(numero, int):
        return True
    if isinstance(numero, float):
        # is_integer() devuelve True para 7.0, False para 7.3
        return numero.is_integer()
    # Si pasan otro tipo (p. ej. str) devolvemos False para ser seguros
    return False


def isiteven(numero: Number) -> bool:
    """Devuelve True si `numero` es un número entero y es par.

    - Números no enteros devuelven False.
    - Ejemplos: 6 -> True, 6.0 -> True, 7 -> False, 7.2 -> False
    """
    if not isitaninteger(numero):
        return False
    # Convertimos a int antes de comprobar la paridad
    return int(numero) % 2 == 0


def main() -> None:
    """Menú interactivo en consola para usar las funciones de la calculadora.

    - Permite seleccionar la operación (sumar, multiplicar, paridad, entero).
    - Pide los números al usuario y muestra el resultado.
    - Está pensado para un uso sencillo desde PowerShell/Terminal.
    """

    def parse_numbers(raw: str) -> list[Number]:
        """Parsea una cadena con números separados por espacios o comas.

        Devuelve una lista de floats/ints. Lanza ValueError si algún token no es numérico.
        Ejemplos válidos: "1 2 3", "1,2,3", "4.5, -3, 0"
        """
        # Normalizamos comas a espacios, luego separamos por espacios
        tokens = raw.replace(",", " ").split()
        if not tokens:
            return []
        nums: list[Number] = []
        for t in tokens:
            # Eliminamos espacios y intentamos convertir a número
            tok = t.strip()
            if tok == "":
                continue
            try:
                # Primero int si es posible (para conservar enteros)
                if "." in tok or "e" in tok.lower():
                    val = float(tok)
                else:
                    val = int(tok)
                nums.append(val)
            except ValueError:
                # Intentamos float por si viene en formato '3.0'
                try:
                    val = float(tok)
                    nums.append(val)
                except ValueError:
                    raise ValueError(f"Token no numérico: '{tok}'")
        return nums

    print("Calculadora versión 2.0")
    print("Elige una opción escribiendo el número correspondiente:")

    while True:
        print("\n1) Sumar varios números")
        print("2) Multiplicar varios números")
        print("3) Verificar si un número es par (isiteven)")
        print("4) Verificar si un número es entero (isitaninteger)")
        print("5) Salir")

        choice = input("Opción (1-5): ").strip()
        if choice == "5" or choice.lower() in ("salir", "q", "exit"):
            print("Saliendo. ¡Hasta luego!")
            break

        if choice == "1":
            raw = input("Introduce números separados por espacio o coma: ")
            try:
                nums = parse_numbers(raw)
            except ValueError as e:
                print("Entrada inválida:", e)
                continue
            result = addmultiplenumbers(nums)
            print("Resultado de la suma:", result)

        elif choice == "2":
            raw = input("Introduce números separados por espacio o coma: ")
            try:
                nums = parse_numbers(raw)
            except ValueError as e:
                print("Entrada inválida:", e)
                continue
            result = multiplymultiplenumbers(nums)
            print("Resultado de la multiplicación:", result)

        elif choice == "3":
            raw = input("Introduce un número: ").strip()
            try:
                nums = parse_numbers(raw)
            except ValueError as e:
                print("Entrada inválida:", e)
                continue
            if not nums:
                print("No se introdujo ningún número")
                continue
            n = nums[0]
            print(f"{n} es par? ->", isiteven(n))

        elif choice == "4":
            raw = input("Introduce un número: ").strip()
            try:
                nums = parse_numbers(raw)
            except ValueError as e:
                print("Entrada inválida:", e)
                continue
            if not nums:
                print("No se introdujo ningún número")
                continue
            n = nums[0]
            print(f"{n} es entero? ->", isitaninteger(n))

        else:
            print("Opción no válida, por favor elige 1-5")


if __name__ == "__main__":
    main()
