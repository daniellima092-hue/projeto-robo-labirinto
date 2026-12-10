"""Busca A*."""

import heapq

from src.busca import Busca, distancia_manhattan
from src.no import No


class BuscaAEstrela(Busca):
    """Fronteira por prioridade: expande o nó com menor f(n) = g(n) + h(n).

    Em caso de empate no f(n), expande primeiro o nó com menor h(n),
    ou seja, o que parece mais perto do objetivo.
    """

    def buscar(self):
        self._nos_expandidos = 0
        objetivo = self.problema.labirinto.objetivo
        inicio = No(self.problema.estado_inicial())
        contador = 0
        h_inicio = distancia_manhattan(inicio.posicao, objetivo)
        fronteira = [(h_inicio, h_inicio, contador, inicio)]
        explorados = set()
        while fronteira:
            _, _, _, no = heapq.heappop(fronteira)
            if self.problema.eh_objetivo(no.posicao):
                return no.caminho()
            if no.posicao in explorados:
                continue
            explorados.add(no.posicao)
            self._nos_expandidos += 1
            for vizinho in self.problema.acoes(no.posicao):
                if vizinho not in explorados:
                    contador += 1
                    g = no.custo + 1
                    h = distancia_manhattan(vizinho, objetivo)
                    heapq.heappush(fronteira, (g + h, h, contador, No(vizinho, no, g)))
        return None
