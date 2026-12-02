import pytest

from src.binario import esBinario
from src.lista import estaEnRango, estaEnLista

LISTA = [6, 14, 11, 3, 2, 1, 15, 19]


def test_binarios_validos():
    assert esBinario("1001")
    assert esBinario("0")
    assert esBinario("0001")


def test_no_binarios():
    assert not esBinario("Hola")
    assert not esBinario("102")
    assert not esBinario("-101")
    assert not esBinario("10.1")


def test_binario_espacios():
    assert not esBinario(" 101")
    assert not esBinario("1 0")


def test_binario_cadena_vacia():
    assert not esBinario("")


def test_binario_tipo_incorrecto():
    with pytest.raises(TypeError):
        esBinario(None)
    with pytest.raises(TypeError):
        esBinario(101)


def test_dentro_del_rango():
    assert estaEnRango(5, 1, 20)


def test_limites():
    assert estaEnRango(1, 1, 20)
    assert estaEnRango(20, 1, 20)


def test_fuera_del_rango():
    assert not estaEnRango(0, 1, 20)
    assert not estaEnRango(21, 1, 20)
    assert not estaEnRango(-5, 1, 20)


def test_rango_tipo_incorrecto():
    with pytest.raises(TypeError):
        estaEnRango("5", 1, 20)
    with pytest.raises(TypeError):
        estaEnRango(None, 1, 20)


def test_esta_en_lista():
    assert estaEnLista(14, LISTA)
    assert estaEnLista(6, LISTA)
    assert estaEnLista(19, LISTA)


def test_no_esta_en_lista():
    assert not estaEnLista(7, LISTA)


def test_lista_vacia():
    assert not estaEnLista(5, [])


def test_texto_no_es_numero():
    assert not estaEnLista("14", LISTA)


def test_lista_none():
    with pytest.raises(TypeError):
        estaEnLista(5, None)
