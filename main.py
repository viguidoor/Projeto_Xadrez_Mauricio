import tabuleiro as tab
import peao
import pecas_linha
import capturas


tabuleiro = tab.criar_tabuleiro()
est_movimento = ""
turno = "B"

while True:
    if turno == "B":
        cor_turno = "Brancas"
    else:
        cor_turno = "Pretas"

    print("\n     Tabuleiro de Xadrez!")
    print("    1  2  3  4  5  6  7  8")
    tab.mostrar_tabuleiro(tabuleiro)
    print("    1  2  3  4  5  6  7  8")
    print(est_movimento)
    print(f"Turno das {cor_turno}")

    est_movimento = ""

    try:
        l_inicial = int(input("Digite o número da linha de origem (0 a 7): ")) - 1
        c_inicial = int(input("Digite o número da coluna de origem (0 a 7): ")) - 1
        l_final = int(input("Digite o número da linha de destino (0 a 7): ")) - 1
        c_final = int(input("Digite o número da coluna de destino (0 a 7): ")) - 1
    except ValueError:
        est_movimento = "Digite apenas números!"
        continue

    if tab.posicao_valida(l_inicial, c_inicial) and tab.posicao_valida(l_final, c_final):
        origem = (l_inicial, c_inicial)
        destino = (l_final, c_final)

        if peao.controlar_turno(tabuleiro, origem, turno):
            posicao_inicial = tabuleiro[l_inicial][c_inicial]
            posicao_final = tabuleiro[l_final][c_final]

            match posicao_inicial.lower():
                case "t":
                    if pecas_linha.movimento_torre(tabuleiro, l_inicial, c_inicial, l_final, c_final):
                        if posicao_final == "#":
                            tab.mover_peca(tabuleiro, l_inicial, c_inicial, l_final, c_final)
                        elif capturas.captura_permitida(tabuleiro, origem, destino):
                            capturas.capturar_peca(tabuleiro, origem, destino)
                        else:
                            est_movimento = "Movimento inválido"
                    else:
                        est_movimento = "Movimento inválido"

                case "b":
                    if pecas_linha.movimento_bispo(tabuleiro, l_inicial, c_inicial, l_final, c_final):
                        if posicao_final == "#":
                            tab.mover_peca(tabuleiro, l_inicial, c_inicial, l_final, c_final)
                        elif capturas.captura_permitida(tabuleiro, origem, destino):
                            capturas.capturar_peca(tabuleiro, origem, destino)
                        else:
                            est_movimento = "Movimento inválido"
                    else:
                        est_movimento = "Movimento inválido"

                case "q":
                    if pecas_linha.movimento_dama(tabuleiro, l_inicial, c_inicial, l_final, c_final):
                        if posicao_final == "#":
                            tab.mover_peca(tabuleiro, l_inicial, c_inicial, l_final, c_final)
                        elif capturas.captura_permitida(tabuleiro, origem, destino):
                            capturas.capturar_peca(tabuleiro, origem, destino)
                        else:
                            est_movimento = "Movimento inválido"
                    else:
                        est_movimento = "Movimento inválido"

                case "c":
                    if capturas.movimento_cavalo(origem, destino):
                        if posicao_final == "#":
                            tab.mover_peca(tabuleiro, l_inicial, c_inicial, l_final, c_final)
                        elif capturas.captura_permitida(tabuleiro, origem, destino):
                            capturas.capturar_peca(tabuleiro, origem, destino)
                        else:
                            est_movimento = "Movimento inválido"
                    else:
                        est_movimento = "Movimento inválido"

                case "r":
                    if capturas.movimento_rei(origem, destino):
                        if posicao_final == "#":
                            tab.mover_peca(tabuleiro, l_inicial, c_inicial, l_final, c_final)
                        elif capturas.captura_permitida(tabuleiro, origem, destino):
                            capturas.capturar_peca(tabuleiro, origem, destino)
                        else:
                            est_movimento = "Movimento inválido"
                    else:
                        est_movimento = "Movimento inválido"

                case "p":
                    if peao.movimento_peao(tabuleiro, origem, destino):
                        if posicao_final == "#":
                            tab.mover_peca(tabuleiro, l_inicial, c_inicial, l_final, c_final)
                        elif capturas.captura_permitida(tabuleiro, origem, destino):
                            capturas.capturar_peca(tabuleiro, origem, destino)
                        else:
                            est_movimento = "Movimento inválido"
                    else:
                        est_movimento = "Movimento inválido"
        else:
            est_movimento = "Não é seu Turno!!!"
    else:
        est_movimento = "Posição Inválida"

    if est_movimento == "":
        turno = peao.trocar_turno(turno)