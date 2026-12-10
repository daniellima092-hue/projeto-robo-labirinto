import os
import unittest

from src.busca import distancia_manhattan
from src.busca_a_estrela import BuscaAEstrela
from src.busca_gulosa import BuscaGulosa
from src.busca_largura import BuscaLargura
from src.busca_profundidade import BuscaProfundidade
from src.labirinto import Labirinto
from src.problema import Problema

CAMINHO_MAPA = os.path.join(os.path.dirname(__file__), "..", "data", "mapa1.txt")

TODAS_AS_BUSCAS = [BuscaLargura, BuscaProfundidade, BuscaGulosa, BuscaAEstrela]

MAPA_SEM_SAIDA = [
    "S#...",
    "##...",
    ".....",
    ".....",
    "....G",
]

# Parede na frente de G: a Gulosa desce em direção a G e precisa dar a volta
MAPA_ARMADILHA = [
    "S...#",
    ".....",
    "...#.",
    "...#.",
    "...#G",
]


def criar_problema_do_arquivo():
    return Problema(Labirinto.de_arquivo(CAMINHO_MAPA))


class TestDistanciaManhattan(unittest.TestCase):
    def test_soma_das_diferencas_de_linha_e_coluna(self):
        self.assertEqual(distancia_manhattan((0, 0), (9, 9)), 18)
        self.assertEqual(distancia_manhattan((3, 5), (1, 2)), 5)

    def test_distancia_para_a_mesma_posicao_eh_zero(self):
        self.assertEqual(distancia_manhattan((4, 4), (4, 4)), 0)


class TestBuscas(unittest.TestCase):
    def assert_caminho_valido(self, problema, caminho):
        """Confere se o caminho sai de S, chega em G e anda uma célula livre por vez."""
        labirinto = problema.labirinto
        self.assertEqual(caminho[0], labirinto.inicio)
        self.assertEqual(caminho[-1], labirinto.objetivo)
        for atual, proxima in zip(caminho, caminho[1:]):
            self.assertIn(proxima, labirinto.vizinhos(atual))

    def test_todas_as_buscas_encontram_um_caminho_valido(self):
        for classe in TODAS_AS_BUSCAS:
            with self.subTest(busca=classe.__name__):
                problema = criar_problema_do_arquivo()
                busca = classe(problema)
                caminho = busca.buscar()
                self.assertIsNotNone(caminho)
                self.assert_caminho_valido(problema, caminho)
                self.assertGreater(busca.nos_expandidos, 0)

    def test_objetivo_inalcancavel_retorna_none(self):
        for classe in TODAS_AS_BUSCAS:
            with self.subTest(busca=classe.__name__):
                busca = classe(Problema(Labirinto(MAPA_SEM_SAIDA)))
                self.assertIsNone(busca.buscar())
                self.assertEqual(busca.nos_expandidos, 1)

    def test_objetivo_vizinho_do_inicio_retorna_caminho_de_um_passo(self):
        for classe in TODAS_AS_BUSCAS:
            with self.subTest(busca=classe.__name__):
                busca = classe(Problema(Labirinto(["SG"])))
                self.assertEqual(busca.buscar(), [(0, 0), (0, 1)])
                self.assertEqual(busca.nos_expandidos, 1)

    def test_buscar_duas_vezes_nao_acumula_nos_expandidos(self):
        for classe in TODAS_AS_BUSCAS:
            with self.subTest(busca=classe.__name__):
                busca = classe(criar_problema_do_arquivo())
                busca.buscar()
                primeira = busca.nos_expandidos
                busca.buscar()
                self.assertEqual(busca.nos_expandidos, primeira)

    def test_bfs_e_a_estrela_encontram_caminho_do_mesmo_tamanho(self):
        bfs = BuscaLargura(criar_problema_do_arquivo()).buscar()
        a_estrela = BuscaAEstrela(criar_problema_do_arquivo()).buscar()
        self.assertEqual(len(bfs) - 1, 18)
        self.assertEqual(len(a_estrela), len(bfs))

    def test_a_estrela_expande_menos_nos_que_bfs(self):
        bfs = BuscaLargura(criar_problema_do_arquivo())
        a_estrela = BuscaAEstrela(criar_problema_do_arquivo())
        bfs.buscar()
        a_estrela.buscar()
        self.assertLess(a_estrela.nos_expandidos, bfs.nos_expandidos)

    def test_a_estrela_no_mapa_aberto_expande_so_o_caminho(self):
        # Sem paredes, todas as células têm o mesmo f(n); o desempate por h(n)
        # faz o A* seguir direto até G em vez de se espalhar como a BFS.
        aberto = ["S....", ".....", ".....", ".....", "....G"]
        bfs = BuscaLargura(Problema(Labirinto(aberto)))
        a_estrela = BuscaAEstrela(Problema(Labirinto(aberto)))
        self.assertEqual(len(a_estrela.buscar()), len(bfs.buscar()))
        self.assertEqual(a_estrela.nos_expandidos, 8)
        self.assertGreater(bfs.nos_expandidos, a_estrela.nos_expandidos)

    def test_dfs_nao_garante_o_menor_caminho(self):
        bfs = BuscaLargura(criar_problema_do_arquivo()).buscar()
        dfs = BuscaProfundidade(criar_problema_do_arquivo()).buscar()
        self.assertGreater(len(dfs), len(bfs))

    def test_gulosa_nao_garante_o_menor_caminho(self):
        bfs = BuscaLargura(Problema(Labirinto(MAPA_ARMADILHA))).buscar()
        gulosa = BuscaGulosa(Problema(Labirinto(MAPA_ARMADILHA))).buscar()
        a_estrela = BuscaAEstrela(Problema(Labirinto(MAPA_ARMADILHA))).buscar()
        self.assertEqual(len(bfs) - 1, 8)
        self.assertGreater(len(gulosa), len(bfs))
        self.assertEqual(len(a_estrela), len(bfs))


if __name__ == "__main__":
    unittest.main()
