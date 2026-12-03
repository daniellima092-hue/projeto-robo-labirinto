"""Nó da árvore de busca."""


class No:
    """Guarda uma posição, o nó de onde se chegou nela e o custo acumulado."""

    def __init__(self, posicao, pai=None, custo=0):
        self._posicao = posicao
        self._pai = pai
        self._custo = custo

    @property
    def posicao(self):
        return self._posicao

    @property
    def pai(self):
        return self._pai

    @property
    def custo(self):
        return self._custo

    def caminho(self):
        """Retorna a lista de posições do nó inicial até este nó."""
        posicoes = []
        no = self
        while no is not None:
            posicoes.append(no.posicao)
            no = no.pai
        posicoes.reverse()
        return posicoes
