
def movimento_peao(tabuleiro, origem, destino):

    linha_origem = origem[0]
    coluna_origem = origem[1]

    linha_destino = destino[0]
    coluna_destino = destino[1]

    # Verifica os limites do tabuleiro
    if not (0 <= linha_origem < 8 and
            0 <= coluna_origem < 8 and
            0 <= linha_destino < 8 and
            0 <= coluna_destino < 8):
        return False

    # Identifica a peca
    peca = tabuleiro[linha_origem][coluna_origem]

    if peca == "PB":
        direcao = -1
        linha_inicial = 6
        adversario = "P"

    elif peca == "PP":
        direcao = 1
        linha_inicial = 1
        adversario = "B"

    else:
        return False

    if origem == destino:
        return False

    # Movimento para frente
    if coluna_origem == coluna_destino:

        if tabuleiro[linha_destino][coluna_destino] is not None:
            return False

        # Uma casa
        if linha_destino == linha_origem + direcao:
            return True

        # Duas casas na primeira jogada
        if (linha_origem == linha_inicial and
                linha_destino == linha_origem + 2 * direcao):

            linha_intermediaria = linha_origem + direcao

            if tabuleiro[linha_intermediaria][coluna_origem] is None:
                return True

    # Captura na diagonal
    elif abs(coluna_destino - coluna_origem) == 1:

        if linha_destino == linha_origem + direcao:

            peca_destino = tabuleiro[linha_destino][coluna_destino]

            if peca_destino is not None:
                if peca_destino.endswith(adversario):
                    return True

    return False

# Controla os turnos
def controlar_turno(tabuleiro, origem, turno_atual):

    linha = origem[0]
    coluna = origem[1]

    peca = tabuleiro[linha][coluna]

    if peca is None:
        return False

    if turno_atual == "B" and peca.endswith("B"):
        return True

    if turno_atual == "P" and peca.endswith("P"):
        return True

    return False


# Alterna os turnos
def trocar_turno(turno_atual):

    if turno_atual == "B":
        return "P"
    else:
        return "B"
