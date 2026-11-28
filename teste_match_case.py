# dia = int(input("Digite o número do dia (1 a 7): "))

# match dia:
#     case 1:
#         print("Domingo")
#     case 2:
#         print("Segunda-feira")
#     case 3:
#         print("Terça-feira")
#     case 4:
#         print("Quarta-feira")
#     case 5:
#         print("Quinta-feira")
#     case 6:
#         print("Sexta-feira")
#     case 7:
#         print("Sabado")
#     case _:
#         print("Dia da semana inválido")







# DIA DA SEMANA COM match/case

dia = int(input("Digite o número do dia (1 a 7): "))  # input RECEBE TEXTO -> int CONVERTE PRA NUMERO

match dia:  # match = "COMPARE A VARIAVEL dia COM OS case ABAIXO"
    case 1:  # SE dia == 1
        print("Domingo")
    case 2:  # SE dia == 2
        print("Segunda-feira")
    case 3:
        print("Terça-feira")
    case 4:
        print("Quarta-feira")
    case 5:
        print("Quinta-feira")
    case 6:
        print("Sexta-feira")
    case 7:
        print("Sábado")
    case _:  # _ = QUALQUER OUTRO VALOR (IGUAL AO else) - SEMPRE POR ÚLTIMO
        print("Dia da semana inválido")

# O PYTHON TESTA DE CIMA PRA BAIXO E PARA NO PRIMEIRO case QUE BATER
# match/case SÓ FUNCIONA NO PYTHON 3.10 OU MAIS NOVO