"""Busca em Profundidade (DFS)."""

from src.busca import Busca
from src.no import No


class BuscaProfundidade(Busca):
    """Fronteira em pilha: expande primeiro o nó mais recente."""

    def buscar(self):
        self._nos_expandidos = 0
        fronteira = [No(self.problema.estado_inicial())]
        explorados = set()
        while fronteira:
            no = fronteira.pop()
            if self.problema.eh_objetivo(no.posicao):
                return no.caminho()
            if no.posicao in explorados:
                continue
            explorados.add(no.posicao)
            self._nos_expandidos += 1
            for vizinho in self.problema.acoes(no.posicao):
                if vizinho not in explorados:
                    fronteira.append(No(vizinho, no, no.custo + 1))
        return None
