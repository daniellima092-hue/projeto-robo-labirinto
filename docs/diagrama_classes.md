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

- **Labirinto:** grade 10x10 com paredes, início `S` e objetivo `G`.
- **No:** posição, nó pai e custo; `caminho()` reconstrói o trajeto.
- **Problema:** estado inicial, teste de objetivo e ações.
- **Busca:** classe abstrata; cada subclasse implementa `buscar()` com uma fronteira diferente (BFS: fila, DFS: pilha, Gulosa: h(n), A\*: g(n) + h(n), ambas com distância de Manhattan).
