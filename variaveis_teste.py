# ==========================================================
# Parte B2 — Variáveis e tipos de dados (básico, 26 a 45)
# Curso de Python — Flexpeak (Prof. Érico)
# Para rodar: python variaveis_teste.py
# ==========================================================

# ---------- 26. Variáveis básicas ----------
# Variável = um nome que guarda um valor. O "=" ATRIBUI (não compara).
print("\n--- 26 ---")
nome = "GuiLL"        # texto (string) vai entre aspas
idade = 37            # número inteiro
altura = 1.86         # número com casas decimais (usa PONTO, não vírgula)
estudante = True      # verdadeiro/falso (sempre com letra maiúscula)
print(nome)
print(idade)
print(altura)
print(estudante)

# ---------- 27. type() de cada variável ----------
# type() mostra qual é o TIPO do valor guardado.
print("\n--- 27 ---")
print(type(nome))       # <class 'str'>   -> string (texto)
print(type(idade))      # <class 'int'>   -> inteiro
print(type(altura))     # <class 'float'> -> decimal
print(type(estudante))  # <class 'bool'>  -> booleano

# ---------- 28. Inteiro negativo e zero ----------
# Negativo e zero continuam sendo int: o sinal não muda o tipo.
print("\n--- 28 ---")
negativo = -15
zero = 0
print(negativo, type(negativo))
print(zero, type(zero))

# ---------- 29. 2.0 é int ou float? ----------
# Basta ter ponto decimal para ser float, mesmo que a parte decimal seja zero.
print("\n--- 29 ---")
numero = 2.0
print(numero, type(numero))   # float

# ---------- 30. Número complexo ----------
# complex = parte real + parte imaginária (o "j" marca a imaginária).
print("\n--- 30 ---")
complexo = 3 + 4j
print(complexo, type(complexo))
print("Parte real:", complexo.real)        # 3.0
print("Parte imaginária:", complexo.imag)  # 4.0

# ---------- 31. Aspas simples x duplas ----------
# Para o Python, tanto faz: as duas criam a mesma string.
print("\n--- 31 ---")
texto1 = 'Olá'
texto2 = "Olá"
print(texto1 == texto2)   # True -> são iguais

# ---------- 32. String com apóstrofo ----------
# Se o texto tem apóstrofo ('), use aspas duplas por fora para não dar erro.
print("\n--- 32 ---")
frase = "Gota d'água"
print(frase)

# ---------- 33. Duas booleanas ----------
print("\n--- 33 ---")
verdadeiro = True
falso = False
print(verdadeiro, type(verdadeiro))
print(falso, type(falso))

# ---------- 34. None ----------
# None representa "nenhum valor" / "vazio" — ex.: algo que ainda não foi preenchido.
print("\n--- 34 ---")
resultado = None
print(resultado, type(resultado))   # <class 'NoneType'>

# ---------- 35. Reatribuir tipos diferentes ----------
# A mesma variável pode guardar tipos diferentes ao longo do programa.
# Isso mostra que Python tem TIPAGEM DINÂMICA: o tipo é do valor, não da variável.
print("\n--- 35 ---")
x = 10
print(x, type(x))
x = "dez"
print(x, type(x))
x = 10.5
print(x, type(x))

# ---------- 36. Lista de 5 frutas ----------
# Lista usa colchetes []. A posição (índice) começa em 0.
# -1 pega o último elemento.
print("\n--- 36 ---")
frutas = ["banana", "maçã", "laranja", "uva", "manga"]
print("Primeira:", frutas[0])
print("Última:", frutas[-1])

# ---------- 37. Alterar uma tupla ----------
# Tupla usa parênteses () e é IMUTÁVEL: não dá para trocar valores depois de criada.
print("\n--- 37 ---")
cores = ("azul", "verde", "vermelho")
print(cores)
# cores[0] = "preto"   # <- tire o # do começo para ver o erro:
# TypeError: 'tuple' object does not support item assignment

# ---------- 38. Dicionário ----------
# Dicionário usa chaves {} e guarda pares CHAVE: VALOR. Acessa pelo nome da chave.
print("\n--- 38 ---")
pessoa = {"nome": "GuiLL", "idade": 37, "cidade": "Manaus"}
print(pessoa["cidade"])

# ---------- 39. Set com números repetidos ----------
# Set (conjunto) não guarda repetidos: eles somem automaticamente.
# A ordem também não é garantida.
print("\n--- 39 ---")
numeros = {1, 2, 2, 3, 3, 3}
print(numeros)   # {1, 2, 3}

# ---------- 40. frozenset ----------
# frozenset é um set "congelado": não aceita adicionar nem remover.
print("\n--- 40 ---")
congelado = frozenset([1, 2, 3])
print(congelado)
# congelado.add(4)   # <- tire o # para ver o erro:
# AttributeError: 'frozenset' object has no attribute 'add'

# ---------- 41. Mesmo valor em 3 variáveis numa linha ----------
print("\n--- 41 ---")
a = b = c = 0
print(a, b, c)

# ---------- 42. Valores diferentes em 3 variáveis numa linha ----------
# Os valores são distribuídos na ordem: 1º vai para o 1º nome, e assim por diante.
print("\n--- 42 ---")
x, y, z = 1, 2, 3
print(x, y, z)

# ---------- 43. Trocar duas variáveis sem auxiliar ----------
print("\n--- 43 ---")
p = 5
q = 9
print("Antes:", p, q)
p, q = q, p      # o Python monta (9, 5) primeiro e depois distribui
print("Depois:", p, q)

# ---------- 44. Nomes válidos e inválidos ----------
# Regras: começa com letra ou _, sem espaços, sem acentos/símbolos especiais,
# não pode ser palavra reservada do Python.
print("\n--- 44 ---")
nome_completo = "válido: letras e _"
_contador = "válido: pode começar com _"
idade2 = "válido: número no meio/fim pode"
print(nome_completo, "|", _contador, "|", idade2)
# Inválidos (dariam erro de sintaxe, por isso estão comentados):
# 2idade = 10        -> não pode começar com número
# nome completo = "" -> não pode ter espaço
# class = "A"        -> "class" é palavra reservada do Python

# ---------- 45. Maiúsculas x minúsculas ----------
# Python é "case sensitive": cidade e Cidade são variáveis DIFERENTES.
print("\n--- 45 ---")
cidade = "Manaus"
Cidade = "Curitiba"
print(cidade)
print(Cidade)