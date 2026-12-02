import tabuleiro
import pecas_linha
import capturas
# Crie a variável com o nome certinho
tabuleiro_inicial = tabuleiro.criar_tabuleiro()

while True:
    # Passe o tabuleiro atual para ser exibido
    print("  0  1  2  3  4  5  6  7")
    tabuleiro.mostrar_tabuleiro(tabuleiro_inicial)
    
    l1 = int(input("Digite a posição inicial da linha: "))
    c1 = int(input("Digite a posição inicial da coluna: "))
    l2 = int(input("Digite a posição final da linha: "))
    c2 = int(input("Digite a posição final da coluna: "))

    tabuleiro.mover_peca(tabuleiro_inicial, l1, c1, l2, c2)
    # Exiba novamente passando o tabuleiro atualizado
    
    
    print(capturas.movimento_rei(tabuleiro_inicial, l1, c1, l2, c2))
    print("#############################")   


   