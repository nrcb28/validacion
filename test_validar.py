import unittest
from validar import validar


class Validacion(unittest.TestCase):
    def test_documentos_validos(self):
        for texto in ['[{"id": 1}, {"id": 2}]', 'null', '1e1000', '"NaN"']:
            validar(texto)

    def test_errores(self):
        for texto in ['{"a":{"x":1,"x":2}}', 'NaN', '-Infinity', 'Infinity', '[1,]', '']:
            with self.subTest(texto=texto), self.assertRaises(ValueError):
                validar(texto)
