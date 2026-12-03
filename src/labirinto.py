"""Representação do labirinto em forma de grade."""

PAREDE = "#"
INICIO = "S"
OBJETIVO = "G"


class Labirinto:
    """Grade de caracteres com paredes, posição inicial e objetivo.

    Posições são tuplas (linha, coluna).
    """

    def __init__(self, linhas):
        self._grade = [list(linha) for linha in linhas if linha.strip()]
        self._validar_formato()
        self._inicio = self._encontrar(INICIO)
        self._objetivo = self._encontrar(OBJETIVO)

    @classmethod
    def de_arquivo(cls, caminho):
        """Cria um labirinto a partir de um arquivo .txt."""
        with open(caminho, encoding="utf-8") as arquivo:
            linhas = arquivo.read().splitlines()
        return cls(linhas)

    @property
    def grade(self):
        return self._grade

    @property
    def inicio(self):
        return self._inicio

    @property
    def objetivo(self):
        return self._objetivo

    @property
    def altura(self):
        return len(self._grade)

    @property
    def largura(self):
        return len(self._grade[0])

    def eh_valida(self, posicao):
        """Retorna True se a posição está dentro da grade e não é parede."""
        linha, coluna = posicao
        if not (0 <= linha < self.altura and 0 <= coluna < self.largura):
            return False
        return self._grade[linha][coluna] != PAREDE

    def vizinhos(self, posicao):
        """Retorna as posições válidas acima, abaixo, à esquerda e à direita."""
        linha, coluna = posicao
        candidatos = [
            (linha - 1, coluna),
            (linha + 1, coluna),
            (linha, coluna - 1),
            (linha, coluna + 1),
        ]
        return [p for p in candidatos if self.eh_valida(p)]

    def _validar_formato(self):
        if not self._grade:
            raise ValueError("O mapa está vazio.")
        largura = len(self._grade[0])
        if any(len(linha) != largura for linha in self._grade):
            raise ValueError("Todas as linhas do mapa devem ter o mesmo tamanho.")

    def _encontrar(self, simbolo):
        posicoes = [
            (i, j)
            for i, linha in enumerate(self._grade)
            for j, celula in enumerate(linha)
            if celula == simbolo
        ]
        if len(posicoes) != 1:
            raise ValueError(f"O mapa deve ter exatamente um '{simbolo}'.")
        return posicoes[0]
