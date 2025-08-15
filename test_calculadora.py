# test_calculadora.py
# Pruebas para "Una mejor calculadora (versión fácil)"

import math
import pytest
from calculadora import (
    addmultiplenumbers,
    multiplymultiplenumbers,
    isiteven,
    isitaninteger,
)

def test_addmultiplenumbers_basico():
    assert addmultiplenumbers([1, 2, 3]) == 6
    assert addmultiplenumbers([-1, 2.5, -3.5]) == -2.0

def test_addmultiplenumbers_vacio():
    assert addmultiplenumbers([]) == 0

def test_multiplymultiplenumbers_basico():
    assert multiplymultiplenumbers([2, 3, 4]) == 24
    assert multiplymultiplenumbers([-2, 0.5]) == -1.0

def test_multiplymultiplenumbers_vacio():
    assert multiplymultiplenumbers([]) == 1

@pytest.mark.parametrize("n, esperado", [
    (0, True),
    (2, True),
    (7, False),
    (8.0, True),     # entero con .0
    (-4.0, True),
    (3.5, False),    # no entero
])
def test_isiteven(n, esperado):
    assert isiteven(n) is esperado

def test_isiteven_excluye_bool():
    assert isiteven(True) is False
    assert isiteven(False) is False

@pytest.mark.parametrize("n, esperado", [
    (7, True),
    (7.0, True),
    (-3.0, True),
    (3.14, False),
])
def test_isitaninteger(n, esperado):
    assert isitaninteger(n) is esperado

def test_isitaninteger_excluye_bool():
    assert isitaninteger(True) is False
    assert isitaninteger(False) is False
