# Projeto de Xadrez em Python

Projeto integrador de Lógica de Programação. O programa cria um tabuleiro virtual, implementa todas as peças, valida movimentos, limites, obstruções, turnos e capturas.

## Como executar

É necessário ter o Python 3.10 ou superior (o código usa `match`). Abra o terminal na pasta do projeto.

Jogo interativo (o usuário digita linha e coluna de origem e destino):

```bash
python main.py
```

Testes automatizados:

```bash
python -m unittest -v testes.py
```

## Arquivos

| Arquivo | Responsabilidade |
|---|---|
| `tabuleiro.py` | Cria, mostra e atualiza o tabuleiro; verifica os limites (`posicao_valida`). |
| `pecas_linha.py` | Movimentos da torre, bispo e dama, com verificação de caminho livre (obstrução). |
| `capturas.py` | Movimentos do rei e do cavalo, comparação de cores e capturas. |
| `peao.py` | Movimento do peão, controle e troca de turnos. |
| `main.py` | Jogo interativo pelo terminal. |
| `testes.py` | Testes do tabuleiro, de todas as peças, das capturas e dos turnos. |

## Convenções do projeto

- O tabuleiro é uma matriz de 8 linhas por 8 colunas.
- Uma posição é uma tupla `(linha, coluna)`; os índices vão de `0` a `7`.
- `#` significa casa vazia.
- Letras **maiúsculas** identificam peças **brancas** e **minúsculas** identificam peças **pretas**.
- `R/r` = rei; `C/c` = cavalo; `T/t` = torre; `B/b` = bispo; `Q/q` = dama; `P/p` = peão.
- As brancas começam nas linhas 6 e 7; as pretas nas linhas 0 e 1.

## Como uma jogada é validada

Em `main.py`, cada jogada passa pelas etapas:

1. `posicao_valida()` — origem e destino dentro do tabuleiro.
2. `controlar_turno()` — a peça de origem pertence ao jogador da vez.
3. Regra da peça (`movimento_torre`, `movimento_bispo`, `movimento_dama`, `movimento_cavalo`, `movimento_rei`, `movimento_peao`), incluindo obstruções.
4. Se o destino está vazio, `mover_peca()`; se tem peça, `captura_permitida()` impede capturar peça da mesma cor e `capturar_peca()` faz a captura.
5. Só depois de uma jogada válida o turno é trocado com `trocar_turno()`.

`mover_peca()` apenas move a peça; as regras são verificadas antes de chamá-la.

## Limitações

Xeque, xeque-mate, roque, promoção e en passant não foram implementados.
