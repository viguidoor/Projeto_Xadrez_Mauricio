
# Projeto Integrador - Jogo de Xadrez em Python

## 1. Objetivo

O objetivo deste projeto é criar um jogo de xadrez em Python,
colocando em prática os conteúdos aprendidos durante as aulas de programação,
como o uso de funções, matrizes, condições, laços de repetição e a organização do código em diferentes módulos.

##2. Funcionalidades do projeto

- Criação do tabuleiro 8 por 8.
- Exibição das peças no terminal.
- Validação das posições do tabuleiro.
- Validação dos movimentos das peças.
- Verificação de obstáculos.
- Captura de peças adversárias.
- Controle e alternância de turnos.
- Testes automatizados.
- Simulação de uma partida.

## 3. Estrutura do projeto

| Arquivo | Função |
|---------|--------|
| main.py | Execução principal do jogo |
| tabuleiro.py | Criação e manipulação do tabuleiro |
| pecas_linha.py | Movimentação das peças |
| capturas.py | Regras de captura |
| peao.py | Movimentação dos peões e controle de turnos |
| testes.py | Testes automatizados |
| README.md | Documentação do projeto |

## 4. Movimentação dos peões

O módulo dos peões considera as seguintes regras:

- Avançar uma casa.
- Avançar duas casas na posição inicial.
- Respeitar a direção de movimento de cada cor.
- Impedir movimentos para trás.
- Impedir movimentos quando houver obstáculos.
- Capturar peças adversárias na diagonal.

## 5. Controle de turnos

O controle de turnos organiza a alternância entre
os jogadores, respeitando a vez das peças brancas
e pretas.

## 6. Testes automatizados

Os testes têm como objetivo verificar:

- Movimentos válidos.
- Movimentos inválidos.
- Presença de obstáculos.
- Captura de peças adversárias.
- Controle e alternância de turnos.

## 7. Como executar o projeto

É necessário possuir o Python instalado no computador.

Para executar o jogo:

```bash
python main.py
```

Para executar os testes:

```bash
python testes.py
```

## 8. Tecnologias utilizadas

- Python
- Visual Studio Code e IDLE
- Biblioteca unittest
- Markdown

## 9. Limitações e melhorias futuras

- Implementação da promoção do peão.
- Implementação da captura en passant.
- Aprimoramento das funcionalidades do jogo.

## 10. Conclusão

A realização deste projeto permitiu colocar em prática os conhecimentos adquiridos durante as aulas,
melhorar nossa compreensão da lógica de programação,
aprender a organizar e testar os códigos, além de desenvolver nossas habilidades de trabalho em equipe.
