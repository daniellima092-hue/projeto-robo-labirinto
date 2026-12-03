"""Definição do problema de busca sobre o labirinto."""


class Problema:
    """Descreve o problema: de onde o robô sai, onde deve chegar e como se move."""

    def __init__(self, labirinto):
        self._labirinto = labirinto

    @property
    def labirinto(self):
        return self._labirinto

    def estado_inicial(self):
        """Retorna a posição inicial do robô (S)."""
        return self._labirinto.inicio

    def eh_objetivo(self, posicao):
        """Retorna True se a posição é o objetivo (G)."""
        return posicao == self._labirinto.objetivo

    def acoes(self, posicao):
        """Retorna as posições para onde o robô pode ir a partir da posição dada."""
        return self._labirinto.vizinhos(posicao)
