#CALCULO DE IMC: PESO/ (Altura x altura)

peso = float(input("digite seu peso (kg): ")) # float ACEITA NUMERO COM PONTO (EX: 70.5)
altura = float(input("Digite a sua altura (m): ")) #ALTURA EM METROS, COM PONTO (EX: 1.75)

imc = peso / (altura * altura) #PARENTESES OBRIGATÓRIOS: ALTURA AO QUADRADO PRIMEIRO

classe="" # CRIA A VARIAVEL VAZIA, QUE VAI GUARDAR O NOME DA CLASSIFICACAO

if imc > 0 and imc < 18.5: # and: AS DUAS CONDICOES PRECISAM SER VERDADEIRAS
    classe = "abaixo do peso" # GUARDA O TEXTO NA VARIAVEL classe
elif imc >= 18.5 and imc < 25: # >= SIGNIFICA "MAIOR OU IGUAL"
    classe = "peso normal"
elif imc >= 25 and imc < 30: # SO TESTA SE TODOS OS DE CIMA DERAM FALSO
    classe = "sobrepeso"
elif imc >= 30 and imc < 35:
    classe = "Obesidade grau 1"
elif imc >= 35 and imc < 40:
    classe = "Obesidade grau 2"
elif imc >= 40: # NAO PRECISA DE LIMITE DE CIMA: QUALQUER VALOR A PARTIR DE 40
    classe = "Obesidade grau 3"
else: # SOBRA SO IMC ZERO OU NEGATIVO (PESO OU ALTURA DIGITADOS ERRADOS)
    classe = "error" # MARCA QUE DEU ERRO PARA TRATAR LA EMBAIXO

if classe != "error": # != SIGNIFICA "DIFERENTE DE"
    print(f"O seu IMC é {imc:.2f} e você está em {classe}.") # f"" COLOCA VARIAVEIS NO TEXTO; :.2f MOSTRA 2 CASAS DECIMAIS
else: # SE A classe FOR "error"
    print("IMC incorreto") # AVISA QUE O CALCULO NAO FAZ SENTIDO
