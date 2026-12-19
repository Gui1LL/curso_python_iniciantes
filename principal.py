# importa todas as funcoes (*) do arquivo minhas_funcoes.py
# assim da pra chamar calcular_media(...) direto, sem prefixo
from minhas_funcoes import *

# exemplo do aniversario
# input() mostra a pergunta e sempre devolve TEXTO (string)
aniversariante = input("Digite o nome do aniversariante: ")
# int() converte o texto para numero inteiro, senao nao da pra fazer conta
# (float() seria para numero decimal, com ponto)
ano_nascimento = int(input(f"{aniversariante} digite o ano que você nasceu: "))   # f-string coloca o nome na pergunta
# chamada da funcao: sempre com () | aniversariante e ano_nascimento sao argumentos
# la dentro viram nome e nascimento (os nomes nao precisam ser iguais)
saudar_aniversario(aniversariante, ano_nascimento)   # argumentos, entram pela posicao

# exercicio da media
num1 = 10   # valores fixos, que vao ser os argumentos
num2 = 11
num3 = 5
num4 = 13
num5 = 17

# a funcao retorna o valor, e o print mostra na tela
print(calcular_media(num1, num2, num3, num4, num5))   # 11.2

# a chamada "vale" o valor retornado, entao da pra usar numa conta
sei_la = 14 * calcular_media(num1, num2, num3, num4, num5)   # 156.8, nao aparece pq nao tem print

# print(soma)  -> da NameError, soma so existe dentro da funcao

# exercicio 24 - contar vogais
frase = input("Digite uma frase: ")   # input devolve texto, aqui nao precisa converter
# a funcao retorna a quantidade, e o print mostra na tela
print(f"Quantidade de vogais: {contar_vogais(frase)}")   # frase e o argumento

# exercicios 25 e 26 - par e positivo
numero = int(input("Digite um número: "))   # int() converte o texto para inteiro, senao o % nao funciona
# eh_par retorna True ou False, e a f-string mostra esse valor
print(f"É par? {eh_par(numero)}")
# eh_positivo tambem retorna True ou False
print(f"É positivo? {eh_positivo(numero)}")
