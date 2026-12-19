# arquivo so com as funcoes (o import executa tudo)
# por isso aqui so tem "def": definir nao executa nada, so a chamada executa


# ------------------------------------------------------------
# Exemplo da aula: saudar_aniversario
# Faz: calcula a idade e mostra uma mensagem de parabens
# Parametros: nome (texto), nascimento (ano, numero inteiro)
# Retorna: nada, so faz print -> retorna None
# ------------------------------------------------------------
# funcao sem retorno, ja tem print dentro
# def = cria a funcao | () = parametros | : = abre o bloco
def saudar_aniversario(nome, nascimento):   # nome e nascimento sao parametros
    # tudo com 4 espacos de recuo faz parte do bloco da funcao
    ano_atual = 2026                        # variavel local, so existe aqui dentro
    idade = ano_atual - nascimento          # "-" subtrai; idade tambem e local
    # f-string: o f antes das aspas deixa colocar variaveis dentro de {}
    print(f"Feliz aniversário {nome}, você tem {idade} anos de vida")   # print so mostra na tela


# ------------------------------------------------------------
# Exemplo da aula: calcular_media
# Faz: calcula a media de 5 numeros
# Parametros: n1, n2, n3, n4, n5 (numeros)
# Retorna: a media (float)
# ------------------------------------------------------------
# funcao com retorno
def calcular_media(n1, n2, n3, n4, n5):   # 5 parametros, recebem os valores pela posicao
    soma = n1 + n2 + n3 + n4 + n5          # "+" soma; soma e variavel local
    media = soma / 5                       # "/" divide e sempre da float (decimal)
    return media    # devolve o valor pra quem chamou
    # return devolve o valor e encerra a funcao; print so mostraria na tela


# ------------------------------------------------------------
# Exercicio 24: contar_vogais
# Faz: conta quantas vogais tem no texto (com ou sem acento)
# Parametros: texto (string)
# Retorna: a quantidade de vogais (int)
# ------------------------------------------------------------
# conta quantas vogais tem no texto
def contar_vogais(texto):
    vogais = "aeiouáéíóúâêôãõà"   # todas as vogais que vamos procurar
    quantidade = 0                # contador comeca em zero (preparar)
    # for: repete uma vez para cada letra do texto
    # .lower(): deixa o texto em minusculas, assim "A" tambem conta
    for letra in texto.lower():
        # in: verifica se a letra esta dentro da string vogais
        if letra in vogais:       # if: so entra se a condicao for verdadeira
            quantidade += 1       # "+=" soma 1 no que ja tinha (quantidade = quantidade + 1)
    # fora do for (recuo menor): so executa depois de passar por todas as letras
    return quantidade             # devolve o total para quem chamou


# ------------------------------------------------------------
# Exercicio 25: eh_par
# Faz: verifica se o numero e par
# Parametros: numero (int)
# Retorna: True se for par, False se for impar (bool)
# ------------------------------------------------------------
def eh_par(numero):
    # "%" da o RESTO da divisao: 8 % 2 = 0, 7 % 2 = 1
    # "==" compara os dois lados e ja da True ou False
    # como a comparacao ja e True/False, da pra retornar direto, sem if
    return numero % 2 == 0


# ------------------------------------------------------------
# Exercicio 26: eh_positivo
# Faz: verifica se o numero e positivo
# Parametros: numero (int)
# Retorna: True se for positivo, False se for negativo ou zero (bool)
# ------------------------------------------------------------
def eh_positivo(numero):
    # ">" compara: so da True se o numero for maior que zero
    # o zero nao e positivo, por isso ">" e nao ">="
    # igual a 25: a comparacao ja e True/False, entao retorna direto
    return numero > 0
