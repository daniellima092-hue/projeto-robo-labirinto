import unittest

from src.no import No


class TestNo(unittest.TestCase):
    def test_no_inicial_tem_custo_zero_e_sem_pai(self):
        no = No((0, 0))
        self.assertIsNone(no.pai)
        self.assertEqual(no.custo, 0)

    def test_caminho_do_no_inicial_tem_so_a_propria_posicao(self):
        self.assertEqual(No((0, 0)).caminho(), [(0, 0)])

    def test_caminho_vai_do_inicio_ate_o_no_atual(self):
        inicio = No((0, 0))
        meio = No((1, 0), inicio, 1)
        fim = No((2, 0), meio, 2)
        self.assertEqual(fim.caminho(), [(0, 0), (1, 0), (2, 0)])

    def test_caminho_nao_inclui_nos_de_outros_ramos(self):
        inicio = No((0, 0))
        No((1, 0), inicio, 1)
        direita = No((0, 1), inicio, 1)
        self.assertEqual(direita.caminho(), [(0, 0), (0, 1)])


if __name__ == "__main__":
    unittest.main()
