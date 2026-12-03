"""Busca A*."""

import heapq

from src.busca import Busca, distancia_manhattan
from src.no import No


class BuscaAEstrela(Busca):
    """Fronteira por prioridade: expande o nó com menor f(n) = g(n) + h(n)."""

    def buscar(self):
        objetivo = self.problema.labirinto.objetivo
        inicio = No(self.problema.estado_inicial())
        contador = 0
        fronteira = [(distancia_manhattan(inicio.posicao, objetivo), contador, inicio)]
        explorados = set()
        while fronteira:
            _, _, no = heapq.heappop(fronteira)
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
                    f = g + distancia_manhattan(vizinho, objetivo)
                    heapq.heappush(fronteira, (f, contador, No(vizinho, no, g)))
        return None
