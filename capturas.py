import tabuleiro as tab


def mesma_cor(tabuleiro: list, l_atual: int, c_atual: int, l_final: int, c_final: int) -> bool:
    """
    Verifica se as peças nas posições de origem e destino pertencem à mesma cor.

    Parâmetros:
        tabuleiro (list): Matriz 8x8 (lista de listas) representando o tabuleiro
            com as peças e '#' nas casas vazias.
        l_atual (int): Índice da linha da posição inicial.
        c_atual (int): Índice da coluna da posição inicial.
        l_final (int): Índice da linha da posição de destino.
        c_final (int): Índice da coluna da posição de destino.

    Retorna:
        bool: True se ambas as casas contiverem peças da mesma cor (ambas
            maiúsculas para brancas ou ambas minúsculas para pretas); False caso
            contrário ou se alguma das casas estiver vazia ('#').
    """
                       # Verificando se as posições estão dentro dos limites do tabuleiro      
    if not (tab.posicao_valida(l_atual, c_atual) and tab.posicao_valida(l_final, c_final)):
        return False          
                                                                 
                       # Definindo a posição inicial e final e armazenando-as nas variaveis p_atual e p_final.
    p_atual = tabuleiro[l_atual][c_atual]
    p_final = tabuleiro[l_final][c_final]


                       # Verificando se alguma das variaveis está vazia e retornando False 
    if(p_atual == "#" or p_final == "#"):
        return False

                       # Verificando se a peça na posição inicial é branca ou preta utilizando a função IsUpper e IsLower!
                       # Retornando False obrigatoriamente se ela não for Maiúscula ou Minúscula.
    if(p_atual.isupper()):
        cor_atual = "branca"
    elif(p_atual.islower()):
        cor_atual = "preta"
    else:
        return False

                       # Verificando se a peça na posição final é branca ou preta utilizando a função IsUpper e IsLower!
                       # Retornando False obrigatoriamente se ela não for Maiúscula ou Minúscula                           
    if(p_final.isupper()):
        cor_final = "branca"
    elif(p_final.islower()):            
        cor_final = "preta"
    else:
        return False
                       # Verificando se a cor da peça na posição inicial e final coincidem,
                       # Retornando True ou False com base no resultado.
    if(cor_atual == cor_final):
        return True
    else:
        return False    

def captura_permitida(tabuleiro: list, l_atual: int, c_atual: int, l_final: int, c_final: int) -> bool:
    """
    Verifica se é permitido realizar uma captura da posição inicial para a final.

    Parâmetros:
        tabuleiro (list): Matriz 8x8 (lista de listas) representando o tabuleiro
            com as peças e '#' nas casas vazias.
        l_atual (int): Índice da linha da posição inicial.
        c_atual (int): Índice da coluna da posição inicial.
        l_final (int): Índice da linha da posição de destino.
        c_final (int): Índice da coluna da posição de destino.

    Retorna:
        bool: True se houver peça na origem e peça adversária no destino;
            False caso contrário ou se alguma das casas estiver vazia ('#').
    """
                         # Verificando se as posições estão dentro dos limites do tabuleiro      
    if not (tab.posicao_valida(l_atual, c_atual) and tab.posicao_valida(l_final, c_final)):
        return False                                                                       

                          # Definindo a posição inicial e final e armazenando-as nas variaveis p_atual e p_final.
    p_atual = tabuleiro[l_atual][c_atual]
    p_final = tabuleiro[l_final][c_final]
                          # Verificando se alguma das variaveis está vazia e retornando False
    if(p_atual == "#" or p_final == "#"):
        return False     
                          # Verificando se as peças na posição inicial e final são da mesma cor,
                          # Utilizando a função mesma_cor() para verificar essa afirmação.
    if(mesma_cor(tabuleiro, l_atual, c_atual, l_final, c_final) == False):
        return True
    else:
        return False

def capturar_peca(tabuleiro: list, l_atual: int, c_atual: int, l_final: int, c_final: int) -> list:
    """
    Executa a captura de uma peça adversária no tabuleiro, movendo a peça de
    origem para o destino e esvaziando a casa inicial.

    Parâmetros:
        tabuleiro (list): Matriz 8x8 (lista de listas) representando o tabuleiro
            com as peças e '#' nas casas vazias.
        l_atual (int): Índice da linha da posição inicial (peça atacante).
        c_atual (int): Índice da coluna da posição inicial (peça atacante).
        l_final (int): Índice da linha da posição de destino (peça adversária).
        c_final (int): Índice da coluna da posição de destino (peça adversária).

    Retorna:
        list: A matriz do tabuleiro atualizada após a captura (ou inalterada
            caso a captura não seja permitida).
    """
                          # Verificando se as posições estão dentro dos limites do tabuleiro      
    if not (tab.posicao_valida(l_atual, c_atual) and tab.posicao_valida(l_final, c_final)):
        return tabuleiro                                                                       

                          # Define a peça que está na posição inicial
    p_atual = tabuleiro[l_atual][c_atual]
                          # Verifica se a captura na posição final é permitida pela função captura_permitida()
    if(captura_permitida(tabuleiro, l_atual, c_atual, l_final, c_final) == True):
                          # Altera o caracter da posição final para a peça que estava na posição inicial,
                          # e esvazia a posição inicial.
        tabuleiro[l_final][c_final] = p_atual
        tabuleiro[l_atual][c_atual] = "#"
                          # Retorna o tabuleiro atualizado após a captura
    return tabuleiro    

def movimento_rei(tabuleiro: list, l_atual: int, c_atual: int, l_final: int, c_final: int) -> bool:
    """
    Verifica se o deslocamento corresponde ao movimento do Rei
    (no máximo uma casa em qualquer direção, sem permanecer parado).

    Parâmetros:
        tabuleiro (list): Matriz 8x8 (lista de listas) representando o tabuleiro.
        l_atual (int): Índice da linha da posição inicial.
        c_atual (int): Índice da coluna da posição inicial.
        l_final (int): Índice da linha da posição de destino.
        c_final (int): Índice da coluna da posição de destino.

    Retorna:
        bool: True se o Rei se mover até 1 casa em linha, coluna ou diagonal; False caso contrário.
    """
                   # Verificando se as posições estão dentro dos limites do tabuleiro
    if not (tab.posicao_valida(l_atual, c_atual) and tab.posicao_valida(l_final, c_final)):
        return False

                    # Calcula a distância absoluta percorrida em linha e coluna em qualquer direção.
    l_percorrida = abs(l_final - l_atual)
    c_percorrida = abs(c_final - c_atual)
                    # Garante que não ultrapasse 1 casa em nenhum eixo e que houve deslocamento real (não ficou na mesma casa).
    if(l_percorrida <= 1 and c_percorrida <= 1 and (l_percorrida > 0 or c_percorrida > 0)):
        return True
    else:
        return False

def movimento_cavalo(tabuleiro: list, l_atual: int, c_atual: int, l_final: int, c_final: int) -> bool:
    """
    Verifica se o deslocamento corresponde ao movimento em 'L' do Cavalo
    (duas casas em um eixo e uma casa no outro).

    Parâmetros:
        tabuleiro (list): Matriz 8x8 (lista de listas) representando o tabuleiro.
        l_atual (int): Índice da linha da posição inicial.
        c_atual (int): Índice da coluna da posição inicial.
        l_final (int): Índice da linha da posição de destino.
        c_final (int): Índice da coluna da posição de destino.

    Retorna:
        bool: True se o movimento seguir o formato em 'L'; False caso contrário.
    """
                   # Verificando se as posições estão dentro dos limites do tabuleiro      
    if not (tab.posicao_valida(l_atual, c_atual) and tab.posicao_valida(l_final, c_final)):
        return False                                                                       

                    # Calcula a distância absoluta percorrida em linhas e colunas (ignora o sentido do movimento).
    l_percorrida = abs(l_final - l_atual)
    c_percorrida = abs(c_final - c_atual)
                    # Verifica se o deslocamento forma um 'L' (2 casas em um eixo e 1 no outro); não exige caminho livre pois o Cavalo salta peças.
    if((l_percorrida == 2 and c_percorrida == 1) or
       (l_percorrida == 1 and c_percorrida == 2)):
        return True
    else:
        return False
