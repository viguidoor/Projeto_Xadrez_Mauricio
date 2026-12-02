import tabuleiro as tab
import peao
import pecas_linha
import capturas


tabuleiro = tab.criar_tabuleiro()
est_movimento = ""
turno = 1
while True:
    if(turno == 1):
        cor_turno = "Brancas"
    else:
        cor_turno = "Pretas"    


    print("     Tabuleiro de Xadrez!")
    print("    1  2  3  4  5  6  7  8")
    tab.mostrar_tabuleiro(tabuleiro)
    print("    1  2  3  4  5  6  7  8")
    print(est_movimento)
    print(f"Turno das {cor_turno}")
    
    l_inicial = int(input("Digite o número da linha de origem: ")) - 1
    c_inicial = int(input("Digite o número da coluna de origeml: ")) - 1
    l_final = int(input("Digite o número da linha de destino: ")) - 1
    c_final = int(input("Digite o número da coluna de destino: ")) - 1
    if(tab.posicao_valida(l_inicial, c_inicial) and tab.posicao_valida(l_final, c_final)):    
        est_movimento = ""
        if(peao.controlar_turno(tabuleiro, l_inicial, c_inicial, turno)):
            est_movimento = ""
            posicao_inicial = tabuleiro[l_inicial][c_inicial]                                                 
            posicao_final = tabuleiro[l_final][c_final]                                                       
            match posicao_inicial.lower():                                                                    
                case "t":                                                                                     
                    if(pecas_linha.movimento_torre(tabuleiro, l_inicial, c_inicial, l_final, c_final)):       
                        if(posicao_final == "#"):                                                             
                            tab.mover_peca(tabuleiro, l_inicial, c_inicial, l_final, c_final)                     
                        else:                                                                                 
                            if(capturas.captura_permitida(tabuleiro, l_inicial, c_inicial, l_final, c_final)):
                                capturas.capturar_peca(tabuleiro, l_inicial, c_inicial, l_final, c_final)
                                     
                            else:                                                                             
                                est_movimento = "Movimento_inválido" 
                    else:                                   
                        est_movimento = "Movimento_inválido"

                case "b":                                                                                     
                    if(pecas_linha.movimento_bispo(tabuleiro, l_inicial, c_inicial, l_final, c_final)):       
                        if(posicao_final == "#"):                                                             
                            tab.mover_peca(tabuleiro, l_inicial, c_inicial, l_final, c_final)
                                             
                        else:                                                                                 
                            if(capturas.captura_permitida(tabuleiro, l_inicial, c_inicial, l_final, c_final)):
                                capturas.capturar_peca(tabuleiro, l_inicial, c_inicial, l_final, c_final)
                                     
                            else:                                                                             
                                est_movimento = "Movimento_inválido"
                    else:
                        est_movimento = "Movimento_inválido"                                                          
                case "q":                                                                                     
                    if(pecas_linha.movimento_dama(tabuleiro, l_inicial, c_inicial, l_final, c_final)):        
                       if(posicao_final == "#"):                                                              
                           tab.mover_peca(tabuleiro, l_inicial, c_inicial, l_final, c_final)                 
                       else:                                                                                  
                           if(capturas.captura_permitida(tabuleiro, l_inicial, c_inicial, l_final, c_final)): 
                               capturas.capturar_peca(tabuleiro, l_inicial, c_inicial, l_final, c_final)
                                     
                           else:                                                                              
                               est_movimento = "Movimento_inválido"
                    else:                                              
                        est_movimento = "Movimento_inválido"                                                            
                case "c":                                                                                     
                    if(capturas.movimento_cavalo(tabuleiro, l_inicial, c_inicial, l_final, c_final)):         
                        if(posicao_final == "#"):                                                             
                            tab.mover_peca(tabuleiro, l_inicial, c_inicial, l_final, c_final)
                                            
                        else:                                                                                 
                            if(capturas.captura_permitida(tabuleiro, l_inicial, c_inicial, l_final, c_final)):
                                capturas.capturar_peca(tabuleiro, l_inicial, c_inicial, l_final, c_final)
                                     
                            else:                                                                             
                                est_movimento = "Movimento_inválido"
                    else:                                           
                        est_movimento = "Movimento_inválido"                                                            
                case "r":                                                                                     
                    if(capturas.movimento_rei(tabuleiro, l_inicial, c_inicial, l_final, c_final)):            
                        if(posicao_final == "#"):                                                             
                            tab.mover_peca(tabuleiro, l_inicial, c_inicial, l_final, c_final)
                                            
                        else:                                                                                 
                            if(capturas.captura_permitida(tabuleiro, l_inicial, c_inicial, l_final, c_final)):
                                capturas.capturar_peca(tabuleiro, l_inicial, c_inicial, l_final, c_final)
                                    
                            else:                                                                             
                                est_movimento = "Movimento_inválido"
                    else:                                   
                        est_movimento = "Movimento_inválido"

                case "p":                                                                                     
                    if(peao.movimento_peao(tabuleiro, l_inicial, c_inicial, l_final, c_final)):               
                        tab.mover_peca(tabuleiro, l_inicial, c_inicial, l_final, c_final)                    
                    else:                                                                                     
                        est_movimento = "Movimento_inválido"                                                        
        else:
            est_movimento = "Não é seu Turno!!!"                                                                       
           
    else:
       est_movimento = "Posição Inválida"

    if(est_movimento == ""):
        turno = peao.trocar_turno(turno) 

                

