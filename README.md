# Robô no Labirinto

Projeto da disciplina de Inteligência Artificial do Instituto Federal de Sergipe, Campus Itabaiana.

## Descrição

Um robô sai da posição inicial `S` e precisa chegar ao objetivo `G` em um labirinto 10x10 com paredes (`#`). A cada passo ele anda uma célula para cima, para baixo, para a esquerda ou para a direita, e cada passo custa 1.

O programa resolve o mesmo labirinto com quatro algoritmos de busca e compara o tamanho do caminho encontrado e o número de nós expandidos:

- Busca em Largura (BFS), com a fronteira em fila.
- Busca em Profundidade (DFS), com a fronteira em pilha.
- Busca Gulosa, que expande primeiro o nó com menor h(n).
- A\*, que expande primeiro o nó com menor f(n) = g(n) + h(n).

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

![Saída dos testes](docs/prints/testes.png)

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

Cada célula mostra passos do caminho / nós expandidos.

| Algoritmo | mapa1 | mapa2 | mapa3 | mapa4 |
|---|---|---|---|---|
| BFS | 18 / 57 | sem caminho / 65 | 18 / 91 | 18 / 99 |
| DFS | 36 / 66 | sem caminho / 65 | 18 / 91 | 90 / 90 |
| Gulosa | 18 / 19 | sem caminho / 65 | 34 / 61 | 18 / 18 |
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

![Saída do programa no mapa1](docs/prints/mapa1-sucesso.png)

### Exemplo de falha: objetivo inalcançável (mapa2)

G está cercado por paredes. Os quatro algoritmos expandem as 65 células que dá para alcançar a partir de S e terminam sem caminho.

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

![Saída do programa no mapa2](docs/prints/mapa2-falha.png)

### Exemplo de falha: a Gulosa não encontra o menor caminho (mapa3)

A Gulosa desce pela coluna da esquerda e segue pela última linha, porque cada um desses passos diminui a distância de Manhattan. Perto de G ela encontra a parede, sobe até a segunda linha para contorná-la e termina com 34 passos. O A* também soma o custo já percorrido, g(n), e por isso fica com o caminho de 18 passos pela segunda linha.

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

![Saída do programa no mapa3](docs/prints/mapa3-falha-gulosa.png)

### Exemplo de falha: a DFS não encontra o menor caminho (mapa4)

Sem paredes, a DFS segue sempre o último vizinho que entrou na pilha e percorre o mapa em zigue-zague. O caminho tem 90 passos, e o menor tem 18.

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

![Saída do programa no mapa4](docs/prints/mapa4-falha-DFS.png)

### Análise

A BFS explora o labirinto em camadas, uma distância de cada vez. Por isso sempre encontra o menor caminho, mas expande muitos nós: 99 no mapa4.

A DFS não garante o menor caminho, porque o resultado depende da ordem em que os vizinhos entram na pilha. No mapa1 ela fez 36 passos e no mapa4 fez 90. No mapa3 ela acertou os 18 passos por acaso.

A Gulosa costuma expandir poucos nós, mas só considera h(n), sem contar quanto já andou. No mapa3 isso a levou para perto da parede e custou 16 passos a mais.

O A\* também encontra o menor caminho, porque a distância de Manhattan nunca é maior que o custo real. Ele expande menos nós que a BFS porque h(n) puxa a busca na direção de G. Quando dois nós empatam no f(n), ele expande antes o de menor h(n). Sem esse desempate, no mapa4 ele se espalharia como a BFS.

Quando não existe caminho (mapa2), todos os algoritmos expandem a área inteira que dá para alcançar antes de concluir que G é inalcançável.

### Limitações

- O robô anda só em 4 direções, e todo passo custa 1.
- A distância de Manhattan ignora as paredes. Em mapas com muitos desvios, ela orienta pouco a Gulosa e o A*.
- A DFS e a Gulosa não garantem o menor caminho.
- Os mapas precisam ser retangulares e ter exatamente um `S` e um `G`.

## Autor

Daniel Santos Lima
