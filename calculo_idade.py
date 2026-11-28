# ==========================================================
# CALCULO DE IDADE: ANO ATUAL - ANO DE NASCIMENTO
# ROTEIRO: 1. ENTRADA -> 2. CONTA -> 3. DECISÃO -> 4. SAÍDA
# ==========================================================


# ---------- 1. ENTRADA: O QUE PRECISO PERGUNTAR? ----------

ano_atual = 2026  # CAIXINHA COM VALOR FIXO (CONSTANTE)

nome = input("Digite o seu nome: ")  # input MOSTRA A PERGUNTA, ESPERA DIGITAR E GUARDA COMO TEXTO (str)

# LER DE DENTRO PRA FORA:
# f"..."  -> MONTA A PERGUNTA USANDO {nome}
# input() -> RECEBE O QUE FOI DIGITADO COMO TEXTO ("2009")
# int()   -> CONVERTE O TEXTO EM NUMERO INTEIRO (2009) PRA PODER FAZER CONTA
ano_nascimento = int(input(f"Olá, {nome}, digite o ano que você nasceu: "))

#print(type(ano_nascimento))  # type MOSTRA O TIPO DA VARIAVEL (int, str, float...) - USADO SÓ PRA TESTAR


# ---------- 2. CONTA: QUE CALCULO FAÇO? ----------

idade = ano_atual - ano_nascimento  # 2026 - 2009 = 17 (SÓ FUNCIONA PORQUE OS DOIS SÃO NUMEROS)


# ---------- 3. DECISÃO: PERGUNTAS DE SIM/NÃO ----------

# OPERADOR TERNARIO (IF EM UMA LINHA SÓ):
# VALOR_SE_VERDADEIRO if CONDIÇÃO else VALOR_SE_FALSO
# LER COMO FRASE: "É True SE a condição for verdade, SENÃO é False"

maior_idade = True if idade >= 18 else False  # 17 >= 18? NÃO -> False
can_vote = True if idade >= 16 else False     # 17 >= 16? SIM -> True (VOTA A PARTIR DOS 16)
can_drive = True if maior_idade else False    # NÃO FAZ CONTA: SÓ OLHA A CAIXINHA maior_idade (False) -> False

# MEMORIA DO PROGRAMA AGORA (EXEMPLO 2009):
# nome = "Gui" | idade = 17 | maior_idade = False | can_vote = True | can_drive = False


# ---------- 4. SAÍDA: O QUE MOSTRO NA TELA? ----------

# f-string: O f ANTES DAS ASPAS TROCA {variavel} PELO VALOR GUARDADO
print(f"Olá, {nome}, você tem {idade} anos de vida !!")

print("maior de idade" if maior_idade else "menor de idade")  # TERNARIO DIRETO DENTRO DO print

# BOOLEANO DIRETO NO if: NÃO PRECISA ESCREVER == True
# O QUE ESTÁ RECUADO (4 ESPAÇOS) PERTENCE AO if OU AO else
if can_vote:                             # can_vote É True? -> ENTRA AQUI
    print("Você já pode votar.")
else:                                    # SE FOR False -> VEM PRA CÁ
    print("Você ainda não pode votar.")

if can_drive:                            # can_drive É False -> PULA O if...
    print("Você já pode tirar a CNH.")
else:                                    # ...E CAI NO else
    print("Você ainda não pode dirigir.")

# not = INVERTE O VALOR (False VIRA True, True VIRA False)
# and = SÓ É True SE OS DOIS LADOS FOREM True
# can_vote (True) and not can_drive (not False = True) -> True and True = True
if can_vote and not can_drive:           # SÓ ENTRA QUEM TEM 16 OU 17 ANOS
    print("Você já vota, mas ainda não dirige.")











































# # # CALCULO DE IDADE: ANO ATUAL - ANO DE NASCIMENTO

# # ano_atual = 2026  # VALOR FIXO (CONSTANTE) DO ANO ATUAL

# # nome = input("Digite o seu nome: ")  # input SEMPRE RETORNA TEXTO (str)
# # ano_nascimento = int(input(f"Olá, {nome}, digite o ano que você nasceu: "))  # int CONVERTE O TEXTO PARA NUMERO INTEIRO (SEM PONTO)
# # #print(type(ano_nascimento))  # type MOSTRA O TIPO DA VARIAVEL (int, str, float...) - USADO PARA TESTAR
# # idade = ano_atual - ano_nascimento  # SUBTRAÇÃO SÓ FUNCIONA PORQUE AMBOS SÃO NUMEROS

# # # OPERADOR TERNARIO: VALOR_SE_VERDADEIRO if CONDIÇÃO else VALOR_SE_FALSO (IF EM UMA LINHA SÓ)
# # maior_idade = True if idade >= 18 else False  # BOOLEANO: GUARDA True OU False
# # can_vote = True if idade >= 16 else False  # PODE VOTAR A PARTIR DOS 16
# # can_drive = True if maior_idade else False  # REUSA A VARIAVEL maior_idade COMO CONDIÇÃO

# # print("maior de idade" if idade >= 18 else "menor de idade")  # TERNARIO DIRETO DENTRO DO print

# # print(f"Olá, {nome}, você tem {idade} anos de vida !!")  # f-string: O f ANTES DAS ASPAS PERMITE USAR {variavel} NO TEXTO



# # #print(mensagem)

# # #if idade >= 18:
# # #    print("Você é maior de idade. ")
    
# # #else: 
# # #    print("Você é menor de idade.")






# # CALCULO DE IDADE: ANO ATUAL - ANO DE NASCIMENTO

# ano_atual = 2026  # VALOR FIXO (CONSTANTE) DO ANO ATUAL

# nome = input("Digite o seu nome: ")  # input SEMPRE RETORNA TEXTO (str)
# ano_nascimento = int(input(f"Olá, {nome}, digite o ano que você nasceu: "))  # int CONVERTE O TEXTO PARA NUMERO INTEIRO (SEM PONTO)
# #print(type(ano_nascimento))  # type MOSTRA O TIPO DA VARIAVEL (int, str, float...) - USADO PARA TESTAR
# idade = ano_atual - ano_nascimento  # SUBTRAÇÃO SÓ FUNCIONA PORQUE AMBOS SÃO NUMEROS

# # OPERADOR TERNARIO: VALOR_SE_VERDADEIRO if CONDIÇÃO else VALOR_SE_FALSO (IF EM UMA LINHA SÓ)
# maior_idade = True if idade >= 18 else False  # BOOLEANO: GUARDA True OU False
# can_vote = True if idade >= 16 else False  # PODE VOTAR A PARTIR DOS 16
# can_drive = True if maior_idade else False  # REUSA A VARIAVEL maior_idade COMO CONDIÇÃO

# print(f"Olá, {nome}, você tem {idade} anos de vida !!")  # f-string: O f ANTES DAS ASPAS PERMITE USAR {variavel} NO TEXTO

# print("maior de idade" if maior_idade else "menor de idade")  # TERNARIO DIRETO DENTRO DO print

# # USANDO OS BOOLEANOS DIRETO NO if (NAO PRECISA DE == True)
# if can_vote:
#     print("Você já pode votar.")
# else:
#     print("Você ainda não pode votar.")

# if can_drive:
#     print("Você já pode tirar a CNH.")
# else:
#     print("Você ainda não pode dirigir.")

# # and = AS DUAS CONDIÇÕES PRECISAM SER VERDADEIRAS / not = INVERTE (True VIRA False)
# if can_vote and not can_drive:  # SÓ ENTRA AQUI QUEM TEM 16 OU 17 ANOS
#     print("Você já vota, mas ainda não dirige.")