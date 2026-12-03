import unittest

from src.busca import Busca
from src.labirinto import Labirinto
from src.problema import Problema

MAPA_PEQUENO = [
    "S..",
    ".#.",
    "..G",
]


class BuscaFalsa(Busca):
    def buscar(self):
        return None


class TestBusca(unittest.TestCase):
    def setUp(self):
        self.problema = Problema(Labirinto(MAPA_PEQUENO))

    def test_busca_abstrata_nao_pode_ser_criada(self):
        with self.assertRaises(TypeError):
            Busca(self.problema)

    def test_subclasse_comeca_sem_nos_expandidos(self):
        busca = BuscaFalsa(self.problema)
        self.assertEqual(busca.nos_expandidos, 0)
        self.assertIs(busca.problema, self.problema)


if __name__ == "__main__":
    unittest.main()
