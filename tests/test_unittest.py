import unittest

from src.binario import esBinario
from src.lista import estaEnRango, estaEnLista


class TestEsBinario(unittest.TestCase):

    def test_binarios_validos(self):
        self.assertTrue(esBinario("1001"))
        self.assertTrue(esBinario("0"))
        self.assertTrue(esBinario("0001"))

    def test_no_binarios(self):
        self.assertFalse(esBinario("Hola"))
        self.assertFalse(esBinario("102"))
        self.assertFalse(esBinario("-101"))
        self.assertFalse(esBinario("10.1"))

    def test_espacios(self):
        self.assertFalse(esBinario(" 101"))
        self.assertFalse(esBinario("1 0"))

    def test_cadena_vacia(self):
        self.assertFalse(esBinario(""))

    def test_tipo_incorrecto(self):
        with self.assertRaises(TypeError):
            esBinario(None)
        with self.assertRaises(TypeError):
            esBinario(101)


class TestEstaEnRango(unittest.TestCase):

    def test_dentro_del_rango(self):
        self.assertTrue(estaEnRango(5, 1, 20))

    def test_limites(self):
        self.assertTrue(estaEnRango(1, 1, 20))
        self.assertTrue(estaEnRango(20, 1, 20))

    def test_fuera_del_rango(self):
        self.assertFalse(estaEnRango(0, 1, 20))
        self.assertFalse(estaEnRango(21, 1, 20))
        self.assertFalse(estaEnRango(-5, 1, 20))

    def test_tipo_incorrecto(self):
        with self.assertRaises(TypeError):
            estaEnRango("5", 1, 20)
        with self.assertRaises(TypeError):
            estaEnRango(None, 1, 20)


class TestEstaEnLista(unittest.TestCase):

    def setUp(self):
        self.lista = [6, 14, 11, 3, 2, 1, 15, 19]

    def test_esta_en_lista(self):
        self.assertTrue(estaEnLista(14, self.lista))
        self.assertTrue(estaEnLista(6, self.lista))
        self.assertTrue(estaEnLista(19, self.lista))

    def test_no_esta_en_lista(self):
        self.assertFalse(estaEnLista(7, self.lista))

    def test_lista_vacia(self):
        self.assertFalse(estaEnLista(5, []))

    def test_texto_no_es_numero(self):
        self.assertFalse(estaEnLista("14", self.lista))

    def test_lista_none(self):
        with self.assertRaises(TypeError):
            estaEnLista(5, None)


if __name__ == "__main__":
    unittest.main()
