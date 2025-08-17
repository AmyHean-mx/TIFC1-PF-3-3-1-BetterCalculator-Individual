# Instructions

Now is your opportunity to build a better calculator. Your calculator can work however you wish it to but it should be usable as a calculator.

Firstly, we're going to separate out of our _interactive_ logic into the `main()` function, like so:

```
def main():
  print("Hello learners!")

if __name__=="__main__":
  main()
```

This is Python _boilerplate_ code, which will only run when the program is invoked by a person. All your code should now be inside a function - either this `main()` function (where you can put things like input statements) or another function.

Automatic grading will be scored out of 8, and will test the functionality of the following functions:

- `addmultiplenumbers([num, num, ..])` - this function must exist in your program, it should take a list of numbers as input, and it should output the sum of those numbers.
- `multiplymultiplenumbers([num, num, ..])` - this function must exist in your program, it should take a list of numbers as input, and it should output the result of multiplying each number in turn with the following number.
- `isiteven(num)` - this function must exist in your program, it should take a single number as input, and it should output a boolean value - `True` if the number is an even, whole number, `False` otherwise.
- `isitaninteger(num)` - this function must exist in your program, it should take a single number as input, and it should output a boolean value - `True` if the number is an integer, `False` otherwise.

**Remember** This project will be automatically graded, and computers are very literal!

**Note:** Use the tests! There's nothing wrong with running the tests until they pass. It's not cheating!

**Note:** If you get stuck getting one function to work, try working on a different one. You might find you can solve later functions more quickly than earlier ones.

## Instalación de dependencias de desarrollo (Windows / PowerShell)

Este proyecto utiliza herramientas de desarrollo y prueba. He añadido un archivo `requirements-dev.txt` con las siguientes librerías:

```
pytest
pytest-cov
black
flake8
isort
mypy
```

Pasos recomendados (PowerShell):

1. Crear y activar un entorno virtual dentro del proyecto:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Si PowerShell bloquea la activación por políticas de ejecución, permite scripts para el usuario:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

2. Actualizar pip e instalar las dependencias de desarrollo:

```powershell
python -m pip install --upgrade pip
pip install -r requirements-dev.txt
```

3. Comandos útiles una vez instaladas las herramientas:

```powershell
# Ejecutar tests
pytest -q

# Formatear el código con Black
black .

# Comprobar estilos con flake8
flake8 .

# Ordenar imports
isort .

# Comprobación estática de tipos
mypy .
```

Si prefieres no usar un entorno virtual, puedes instalar localmente para el usuario:

```powershell
python -m pip install --user -r requirements-dev.txt
```

Si quieres que ejecute la instalación aquí (en tu máquina) o que añada un `requirements.txt` con dependencias de ejecución, dime y lo hago.
