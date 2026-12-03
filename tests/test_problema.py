import unittest

from src.labirinto import Labirinto
from src.problema import Problema

MAPA_PEQUENO = [
    "S..",
    ".#.",
    "..G",
]


class TestProblema(unittest.TestCase):
    def setUp(self):
        self.problema = Problema(Labirinto(MAPA_PEQUENO))

    def test_estado_inicial_eh_a_posicao_de_s(self):
        self.assertEqual(self.problema.estado_inicial(), (0, 0))

    def test_eh_objetivo_so_na_posicao_de_g(self):
        self.assertTrue(self.problema.eh_objetivo((2, 2)))
        self.assertFalse(self.problema.eh_objetivo((0, 0)))
        self.assertFalse(self.problema.eh_objetivo((2, 1)))

    def test_acoes_sao_os_vizinhos_validos(self):
        self.assertEqual(self.problema.acoes((1, 0)), [(0, 0), (2, 0)])


if __name__ == "__main__":
    unittest.main()
