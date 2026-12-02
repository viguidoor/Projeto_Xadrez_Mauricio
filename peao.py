import capturas
import tabuleiro as tab



def movimento_peao(tabuleiro: list, l_atual: int, c_atual: int, l_final: int, c_final: int) -> bool:
    """
    Verifica se o deslocamento do peão (branco 'P' ou preto 'p') é válido,
    considerando avanço de 1 casa, avanço de 2 casas na posição inicial,
    captura na diagonal e bloqueio de movimento para trás.

    Parâmetros:
        tabuleiro (list): Matriz 8x8 representando o tabuleiro com as peças e '#' nas casas vazias.
        l_atual (int): Índice da linha da posição inicial.
        c_atual (int): Índice da coluna da posição inicial.
        l_final (int): Índice da linha da posição de destino.
        c_final (int): Índice da coluna da posição de destino.

    Retorna:
        bool: True se o movimento do peão for válido; False caso contrário.
    """
                                  # Verificando se as posições estão dentro dos limites do tabuleiro
    if not (tab.posicao_valida(l_atual, c_atual) and tab.posicao_valida(l_final, c_final)):
        return False
                                  # Definindo a quantidade de casas percorridas pelo peão em linha e coluna
    l_percorrida = l_final - l_atual
    c_percorrida = c_final - c_atual
    
                                 # Definindo a peça inicial, a peça no destino e verificando se a captura é permitida
    peca_inicial = tabuleiro[l_atual][c_atual]
    destino = tabuleiro[l_final][c_final]
    captura_p = capturas.captura_permitida(tabuleiro, l_atual, c_atual, l_final, c_final)

                                 # Verificando se o movimento do peão preto é válido de acordo com as regras do xadrez
    if(peca_inicial == "p"):
                                 # Verificando se o peão está na posição inicial (linha 1) e se o movimento é válido
        if(l_atual == 1):
            if((l_percorrida == 2 and c_percorrida == 0 and tabuleiro[l_atual + 1][c_atual] == "#" and  destino == "#") or
               (l_percorrida == 1 and c_percorrida == 0 and destino == "#") or
               (l_percorrida == 1 and (c_percorrida == 1 or c_percorrida == -1) and captura_p == True)):
                return True
            else:
                return False
                                # Verificando se o movimento do peão é válido quando não está na posição inicial  
        elif(l_percorrida == 1 and c_percorrida == 0 and destino == "#" or
             l_percorrida == 1 and (c_percorrida == 1 or c_percorrida == -1) and captura_p == True):
            return True
        else:
            return False
                                # Verificando se o movimento do peão branco é válido de acordo com as regras do xadrez
    elif(peca_inicial == "P"):
        if(l_atual == 6):      
                                # Verificando se o peão está na posição inicial (linha 6) e se o movimento é válido
            if((l_percorrida == -2 and c_percorrida == 0 and tabuleiro[l_atual - 1][c_atual] == "#" and destino == "#") or
               (l_percorrida == -1 and c_percorrida == 0 and destino == "#") or
               (l_percorrida == -1 and (c_percorrida == 1 or c_percorrida == -1) and captura_p == True)): 
                return True
            else:
                return False
                                # Verificando se o movimento do peão é válido quando não está na posição inicial
        elif(l_percorrida == -1 and c_percorrida == 0 and destino == "#" or    
             l_percorrida == -1 and (c_percorrida == 1 or c_percorrida == -1) and captura_p == True):
            return True      
        else:           
            return False
    else:
        return False


def controlar_turno(tabuleiro: list, l_atual: int, c_atual: int, turno: int) -> bool:
    """
    Verifica se a peça selecionada na posição inicial pertence ao jogador
    do turno atual (brancas ou pretas).

    Parâmetros:
        tabuleiro (list): Matriz 8x8 (lista de listas) representando o tabuleiro
            com as peças e '#' nas casas vazias.
        l_atual (int): Índice da linha da posição inicial.
        c_atual (int): Índice da coluna da posição inicial.
        turno (int): Indicador do turno atual (1 para as peças brancas/maiúsculas
            e 2 para as peças pretas/minúsculas).

    Retorna:
        bool: True se a posição for válida, não estiver vazia ('#') e a cor da
            peça corresponder ao jogador da vez; False caso contrário.
    """          

    if not (tab.posicao_valida(l_atual, c_atual)):
        return False                                                                       

    peca_atual = tabuleiro[l_atual][c_atual]

    if(peca_atual == "#"):
        return False

    if(peca_atual.isupper() and turno == 1):
        return True
    
    elif(peca_atual.islower() and turno == 2):
        return True
    else:
        return False


def trocar_turno(turno: int) -> int:
    """
    Alterna o turno entre o jogador das peças brancas e o jogador das peças pretas
    após a conclusão de uma jogada válida.

    Parâmetros:
        turno (int): Indicador do turno atual (1 para brancas ou 2 para pretas).

    Retorna:
        int: O indicador do próximo jogador (2 se o turno atual for 1, ou 1 caso contrário).
    """
    
    if turno == 1:
        return 2
    return 1   