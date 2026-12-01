"""Funções de movimento do rei e do cavalo, cores e capturas."""

from tabuleiro import posicao_valida


def distancia(inicio: int, fim: int) -> int:
    """Calcula a diferença entre dois números, sem retornar valor negativo."""
    # Calcula a distância sem usar valores negativos.
    if fim >= inicio:
        return fim - inicio
    else:
        return inicio - fim


def movimento_rei(origem, destino) -> bool:
    """Verifica se o rei pode se deslocar da origem até o destino.

    As posições seguem o formato [linha, coluna].
    Retorna True se o deslocamento for válido, sem verificar xeque.
    """
    # A posição tem dois valores: linha e coluna.
    linha_inicial = origem[0]
    coluna_inicial = origem[1]
    linha_final = destino[0]
    coluna_final = destino[1]

    # Confere se as duas posições estão dentro do tabuleiro.
    if not posicao_valida(linha_inicial, coluna_inicial):
        return False
    if not posicao_valida(linha_final, coluna_final):
        return False

    # Calcula quantas casas a peça percorre em cada direção.
    casas_linha = distancia(linha_inicial, linha_final)
    casas_coluna = distancia(coluna_inicial, coluna_final)

    # Não permite que o rei fique na mesma casa.
    if casas_linha == 0 and casas_coluna == 0:
        return False

    # O rei anda uma casa em qualquer direção, inclusive na diagonal.
    # Aqui não é verificado se o rei está em xeque.
    if casas_linha <= 1 and casas_coluna <= 1:
        return True

    return False


def movimento_cavalo(origem, destino) -> bool:
    """Verifica se o cavalo realiza um movimento em L.

    Recebe a origem e o destino no formato [linha, coluna].
    Retorna True se o deslocamento for válido, ou False caso contrário.
    """
    # A posição tem dois valores: linha e coluna.
    linha_inicial = origem[0]
    coluna_inicial = origem[1]
    linha_final = destino[0]
    coluna_final = destino[1]

    # Confere se as duas posições estão dentro do tabuleiro.
    if not posicao_valida(linha_inicial, coluna_inicial):
        return False
    if not posicao_valida(linha_final, coluna_final):
        return False

    # Calcula quantas casas a peça percorre em cada direção.
    casas_linha = distancia(linha_inicial, linha_final)
    casas_coluna = distancia(coluna_inicial, coluna_final)

    # Movimento em L: duas casas em uma direção e uma na outra.
    # O cavalo pode pular outras peças.
    if casas_linha == 2 and casas_coluna == 1:
        return True
    if casas_linha == 1 and casas_coluna == 2:
        return True

    return False


def mesma_cor(peca1: str, peca2: str) -> bool:
    """Verifica se duas peças possuem a mesma cor.

    Maiúsculas representam as brancas e minúsculas, as pretas.
    Retorna False se alguma das casas estiver vazia.
    """
    # Casa vazia não tem cor.
    if peca1 == "#" or peca2 == "#":
        return False

    # Letras maiúsculas representam as peças brancas.
    if peca1.isupper() and peca2.isupper():
        return True

    # Letras minúsculas representam as peças pretas.
    if peca1.islower() and peca2.islower():
        return True

    return False


def captura_permitida(tabuleiro: list, origem, destino) -> bool:
    """Verifica se existem duas peças de cores diferentes em posições válidas.

    Recebe a matriz do tabuleiro e as coordenadas de origem e destino.
    Retorna True se a captura for permitida pela ocupação e pela cor.
    Não verifica o movimento da peça nem altera o tabuleiro.
    """
    # A posição tem dois valores: linha e coluna.
    linha_inicial = origem[0]
    coluna_inicial = origem[1]
    linha_final = destino[0]
    coluna_final = destino[1]

    # Confere se as duas posições estão dentro do tabuleiro.
    if not posicao_valida(linha_inicial, coluna_inicial):
        return False
    if not posicao_valida(linha_final, coluna_final):
        return False

    # A peça não pode capturar a si mesma.
    if linha_inicial == linha_final and coluna_inicial == coluna_final:
        return False

    # Busca as peças nas duas posições da matriz.
    peca_origem = tabuleiro[linha_inicial][coluna_inicial]
    peca_destino = tabuleiro[linha_final][coluna_final]

    # Para existir uma captura, as duas casas precisam ter peças.
    if peca_origem == "#" or peca_destino == "#":
        return False

    # Não pode capturar peça da mesma cor.
    if mesma_cor(peca_origem, peca_destino):
        return False

    return True


def capturar_peca(tabuleiro: list, origem, destino) -> bool:
    """Realiza a captura e atualiza a matriz do tabuleiro.

    Verifica a captura e valida o deslocamento do rei ou do cavalo.
    Os movimentos das demais peças devem ser validados fora desta função.
    Retorna True se a captura ocorrer, ou False caso contrário.
    """
    # Antes de mover, verifica as posições, as peças e suas cores.
    if not captura_permitida(tabuleiro, origem, destino):
        return False

    # A posição tem dois valores: linha e coluna.
    linha_inicial = origem[0]
    coluna_inicial = origem[1]
    linha_final = destino[0]
    coluna_final = destino[1]

    peca = tabuleiro[linha_inicial][coluna_inicial]

    # Valida o movimento do rei, seja branco ou preto.
    if peca == "R" or peca == "r":
        if not movimento_rei(origem, destino):
            return False

    # Valida o movimento do cavalo, seja branco ou preto.
    if peca == "C" or peca == "c":
        if not movimento_cavalo(origem, destino):
            return False

    # Coloca a peça atacante no destino e deixa a origem vazia.
    # Os movimentos das outras peças não são validados nesta função.
    tabuleiro[linha_final][coluna_final] = peca
    tabuleiro[linha_inicial][coluna_inicial] = "#"
    return True
