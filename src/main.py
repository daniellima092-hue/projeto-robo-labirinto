"""Ponto de entrada do projeto Robô no Labirinto."""

import sys

from src.busca_a_estrela import BuscaAEstrela
from src.busca_gulosa import BuscaGulosa
from src.busca_largura import BuscaLargura
from src.busca_profundidade import BuscaProfundidade
from src.labirinto import Labirinto
from src.problema import Problema

MAPA_PADRAO = "data/mapa1.txt"
MARCA_CAMINHO = "*"


def mensagem_boas_vindas():
    """Retorna a mensagem exibida ao iniciar o programa."""
    return "Hello World - Robô no Labirinto"


def desenhar_caminho(labirinto, caminho):
    """Retorna o mapa em texto com o caminho marcado por '*' (S e G ficam visíveis)."""
    grade = [linha[:] for linha in labirinto.grade]
    for linha, coluna in caminho or []:
        if grade[linha][coluna] == ".":
            grade[linha][coluna] = MARCA_CAMINHO
    return "\n".join("".join(linha) for linha in grade)


def main(caminho_mapa):
    print(mensagem_boas_vindas())
    print(f"Mapa: {caminho_mapa}\n")
    labirinto = Labirinto.de_arquivo(caminho_mapa)

    buscas = [
        ("BFS (Largura)", BuscaLargura),
        ("DFS (Profundidade)", BuscaProfundidade),
        ("Gulosa", BuscaGulosa),
        ("A*", BuscaAEstrela),
    ]
    for nome, classe in buscas:
        busca = classe(Problema(labirinto))
        caminho = busca.buscar()
        print(f"== {nome}")
        if caminho is None:
            print("Nenhum caminho encontrado.")
        else:
            print(f"Tamanho do caminho: {len(caminho) - 1} passos")
        print(f"Nós expandidos: {busca.nos_expandidos}")
        print(desenhar_caminho(labirinto, caminho))
        print()


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else MAPA_PADRAO)
