"""Busca Gulosa pela melhor escolha."""

import heapq

from src.busca import Busca, distancia_manhattan
from src.no import No


class BuscaGulosa(Busca):
    """Fronteira por prioridade: expande o nó com menor h(n)."""

    def buscar(self):
        self._nos_expandidos = 0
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
                    h = distancia_manhattan(vizinho, objetivo)
                    heapq.heappush(fronteira, (h, contador, No(vizinho, no, no.custo + 1)))
        return None
