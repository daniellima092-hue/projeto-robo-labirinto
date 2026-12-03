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

Por padrão o programa usa `data/mapa1.txt`. Para usar outro mapa, passe o arquivo:

```bash
python -m src.main data/mapa3.txt
```

Para cada algoritmo, o programa mostra o tamanho do caminho, o número de nós expandidos e o mapa com o caminho marcado por `*`.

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

### Mapas usados

| Mapa | Descrição |
|---|---|
| `mapa1.txt` | Mapa do documento de definição |
| `mapa2.txt` | Igual ao mapa1, mas com G cercado por paredes (sem solução) |
| `mapa3.txt` | Parede na frente de G, com passagem só por cima |
| `mapa4.txt` | Sem paredes |

### Tabela comparativa

Cada célula mostra **passos do caminho / nós expandidos**.

| Algoritmo | mapa1 | mapa2 | mapa3 | mapa4 |
|---|---|---|---|---|
| BFS | 18 / 57 | sem caminho / 65 | 18 / 91 | 18 / 99 |
| DFS | 36 / 66 | sem caminho / 65 | 18 / 91 | 90 / 90 |
| Gulosa | 18 / 19 | sem caminho / 65 | **34** / 61 | 18 / 18 |
| A* | 18 / 19 | sem caminho / 65 | 18 / 82 | 18 / 18 |

### Exemplo de sucesso: BFS no mapa1

```
== BFS (Largura)
Tamanho do caminho: 18 passos
Nós expandidos: 57
S..#......
*#.#.###..
*#.....#..
*####.#.#.
****.#....
###*.###..
..#*#...#.
...*#.#...
.##***###.
....#****G
```

### Exemplo de falha: objetivo inalcançável (mapa2)

G está cercado por paredes. Os quatro algoritmos exploram todas as 65 células que dá para alcançar a partir de S e terminam sem caminho.

```
== BFS (Largura)
Nenhum caminho encontrado.
Nós expandidos: 65
S..#......
.#.#.###..
.#.....#..
.####.#.#.
.....#....
###..###..
..#.#...#.
....#.#...
.##...####
....#...#G
```

### Exemplo de falha: a Gulosa não encontra o menor caminho (mapa3)

A Gulosa desce em direção a G porque cada passo diminui a distância de Manhattan. Ela bate na parede, precisa subir e dar a volta, e faz 34 passos. O A* soma o custo já percorrido, g(n), e encontra o caminho de 18 passos.

```
== Gulosa                       == A*
Tamanho do caminho: 34 passos   Tamanho do caminho: 18 passos
Nós expandidos: 61              Nós expandidos: 82
S.........                      S.........
*......***                      **********
*......*#*                      ........#*
*......*#*                      ........#*
*......*#*                      ........#*
*......*#*                      ........#*
*......*#*                      ........#*
*......*#*                      ........#*
*......*#*                      ........#*
********#G                      ........#G
```

### Exemplo de falha: a DFS não encontra o menor caminho (mapa4)

Sem paredes, a DFS vai sempre pelo vizinho mais recente e percorre o mapa em zigue-zague: 90 passos, quando o menor caminho tem 18.

```
== DFS (Profundidade)
Tamanho do caminho: 90 passos
Nós expandidos: 90
S*********
**********
**********
**********
**********
**********
**********
**********
**********
.........G
```

### Análise

- **BFS** sempre encontra o menor caminho, porque explora o labirinto em camadas, mas expande muitos nós.
- **DFS** não garante o menor caminho. O resultado depende da ordem em que os vizinhos são visitados (mapa1 e mapa4). No mapa3 ela teve sorte e achou o menor caminho.
- **Gulosa** costuma expandir poucos nós, mas olha só o h(n). Por isso cai em armadilhas como a do mapa3.
- **A\*** encontra o menor caminho, como a BFS, e expande menos nós, porque a distância de Manhattan nunca superestima o custo real. Em caso de empate no f(n), ele prefere o nó com menor h(n), o que evita espalhar a busca no mapa4.
- Quando não existe caminho (mapa2), todos os algoritmos precisam explorar toda a área alcançável antes de concluir.

### Limitações

- O robô anda só em 4 direções, e todo passo custa 1.
- A distância de Manhattan ignora as paredes. Em mapas com muitos desvios, ela orienta pouco a Gulosa e o A*.
- A DFS e a Gulosa não garantem o menor caminho.
- Os mapas precisam ser retangulares e ter exatamente um `S` e um `G`.

## Autor

Daniel Santos Lima
