import unittest

from src.labirinto import Labirinto
from src.main import desenhar_caminho, mensagem_boas_vindas


class TestMain(unittest.TestCase):
    def test_mensagem_boas_vindas(self):
        self.assertEqual(mensagem_boas_vindas(), "Hello World - Robô no Labirinto")

    def test_desenhar_caminho_marca_so_as_celulas_livres(self):
        labirinto = Labirinto(["S..", ".#.", "..G"])
        caminho = [(0, 0), (1, 0), (2, 0), (2, 1), (2, 2)]
        self.assertEqual(desenhar_caminho(labirinto, caminho), "S..\n*#.\n**G")

    def test_desenhar_sem_caminho_mostra_o_mapa_original(self):
        labirinto = Labirinto(["S..", ".#.", "..G"])
        self.assertEqual(desenhar_caminho(labirinto, None), "S..\n.#.\n..G")


if __name__ == "__main__":
    unittest.main()
