# Robô no Labirinto

Projeto da disciplina de Inteligência Artificial do Instituto Federal de Sergipe, Campus Itabaiana.

## Descrição

Um robô precisa sair da posição inicial **S** e chegar ao objetivo **G** em um labirinto 10x10 com paredes (`#`). A cada passo ele se move uma célula para cima, para baixo, para a esquerda ou para a direita, e cada passo custa 1.

O programa resolve o mesmo labirinto com quatro algoritmos de busca e compara o **tamanho do caminho** encontrado e o **número de nós expandidos**:

- **Busca em Largura (BFS):** usa uma fila.
- **Busca em Profundidade (DFS):** usa uma pilha.
- **Busca Gulosa:** escolhe o nó com menor h(n).
- **A\*:** escolhe o nó com menor f(n) = g(n) + h(n).

A heurística h(n) é a distância de Manhattan até o objetivo.

Exemplo de mapa (`S` início, `G` objetivo, `#` parede, `.` livre):

```
S..#......
.#.#.###..
.#.....#..
.####.#.#.
.....#....
###..###..
..#.#...#.
....#.#...
.##...###.
....#....G
```

O documento de definição está em [docs/definicao.pdf](docs/definicao.pdf) e o diagrama de classes em [docs/diagrama_classes.md](docs/diagrama_classes.md).

## Requisitos

- Python 3 (apenas a biblioteca padrão)

## Instalação

```bash
git clone https://github.com/daniellima092-hue/projeto-robo-labirinto.git
cd projeto-robo-labirinto
```

Opcionalmente, crie um ambiente virtual:

```bash
python -m venv .venv
```

## Execução

Na raiz do projeto:

```bash
python -m src.main
```

## Testes

```bash
python -m unittest discover tests
```

## Estrutura

```
projeto-robo-labirinto/
├── data/      mapas do labirinto (.txt)
├── docs/      documento de definição e diagrama de classes
├── src/       código-fonte
└── tests/     testes de unidade
```

## Resultados

Em desenvolvimento.

## Autor

Daniel Santos Lima
