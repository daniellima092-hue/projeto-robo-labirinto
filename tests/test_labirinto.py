import os
import unittest

from src.labirinto import Labirinto

CAMINHO_MAPA = os.path.join(os.path.dirname(__file__), "..", "data", "mapa1.txt")

MAPA_PEQUENO = [
    "S..",
    ".#.",
    "..G",
]


class TestLabirinto(unittest.TestCase):
    def setUp(self):
        self.labirinto = Labirinto(MAPA_PEQUENO)

    def test_carrega_mapa_do_arquivo_com_dimensoes_10x10(self):
        labirinto = Labirinto.de_arquivo(CAMINHO_MAPA)
        self.assertEqual(labirinto.altura, 10)
        self.assertEqual(labirinto.largura, 10)
        self.assertEqual(labirinto.inicio, (0, 0))
        self.assertEqual(labirinto.objetivo, (9, 9))

    def test_parede_nao_eh_valida(self):
        self.assertFalse(self.labirinto.eh_valida((1, 1)))

    def test_posicao_fora_da_grade_nao_eh_valida(self):
        self.assertFalse(self.labirinto.eh_valida((-1, 0)))
        self.assertFalse(self.labirinto.eh_valida((0, 3)))
        self.assertFalse(self.labirinto.eh_valida((3, 0)))

    def test_celula_livre_eh_valida(self):
        self.assertTrue(self.labirinto.eh_valida((0, 1)))

    def test_vizinhos_do_canto_ficam_dentro_da_grade(self):
        self.assertEqual(self.labirinto.vizinhos((0, 0)), [(1, 0), (0, 1)])

    def test_vizinhos_nao_incluem_parede(self):
        self.assertEqual(self.labirinto.vizinhos((0, 1)), [(0, 0), (0, 2)])

    def test_mapa_sem_objetivo_gera_erro(self):
        with self.assertRaises(ValueError):
            Labirinto(["S..", "...", "..."])

    def test_mapa_vazio_gera_erro(self):
        with self.assertRaises(ValueError):
            Labirinto([])

    def test_mapa_sem_inicio_gera_erro(self):
        with self.assertRaises(ValueError):
            Labirinto(["...", "...", "..G"])

    def test_mapa_com_dois_inicios_gera_erro(self):
        with self.assertRaises(ValueError):
            Labirinto(["S.S", "...", "..G"])

    def test_mapa_com_linhas_de_tamanhos_diferentes_gera_erro(self):
        with self.assertRaises(ValueError):
            Labirinto(["S..", "..", "..G"])


if __name__ == "__main__":
    unittest.main()
