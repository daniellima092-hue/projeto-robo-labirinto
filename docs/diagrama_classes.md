# Diagrama de Classes

```mermaid
classDiagram
    class Labirinto {
        -grade
        -inicio
        -objetivo
        +eh_valida(posicao)
        +vizinhos(posicao)
    }

    class No {
        -posicao
        -pai
        -custo
        +caminho()
    }

    class Problema {
        -labirinto
        +estado_inicial()
        +eh_objetivo(posicao)
        +acoes(posicao)
    }

    class Busca {
        <<abstract>>
        -problema
        -nos_expandidos
        +buscar()
    }

    Labirinto <-- Problema
    Problema <-- Busca
    No <-- Busca

    Busca <|-- BuscaLargura
    Busca <|-- BuscaProfundidade
    Busca <|-- BuscaGulosa
    Busca <|-- BuscaAEstrela
```

`Labirinto` guarda a grade 10x10 com as paredes, o início `S` e o objetivo `G`.

`No` guarda a posição, o nó pai e o custo. O método `caminho()` volta pelos pais para montar o trajeto.

`Problema` define o estado inicial, o teste de objetivo e as ações.

`Busca` é abstrata. Cada subclasse implementa `buscar()` com uma fronteira diferente: fila na BFS, pilha na DFS, prioridade por h(n) na Gulosa e por g(n) + h(n) no A\*. As duas últimas usam a distância de Manhattan como h(n).
