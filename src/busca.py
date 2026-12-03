"""Classe base das estratégias de busca."""

from abc import ABC, abstractmethod


def distancia_manhattan(a, b):
    """Número de passos entre duas posições sem considerar paredes."""
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


class Busca(ABC):
    """Base abstrata: cada subclasse implementa buscar() com sua própria fronteira."""

    def __init__(self, problema):
        self._problema = problema
        self._nos_expandidos = 0

    @property
    def problema(self):
        return self._problema

    @property
    def nos_expandidos(self):
        return self._nos_expandidos

    @abstractmethod
    def buscar(self):
        """Retorna a lista de posições de S até G, ou None se não houver caminho."""
