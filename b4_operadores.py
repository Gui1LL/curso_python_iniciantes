# ==========================================================
# Parte B4 — Operadores aritméticos (básico, 126 a 141)
# Curso de Python — Flexpeak (Prof. Érico)
# Para rodar: python b4_operadores.py
# Atenção: alguns exercícios pedem números (input). Digite e dê Enter.
# ==========================================================

# ---------- 126. As quatro operações ----------
print("\n--- 126 ---")
print("15 + 4 =", 15 + 4)   # 19
print("15 - 4 =", 15 - 4)   # 11
print("15 * 4 =", 15 * 4)   # 60
print("15 / 4 =", 15 / 4)   # 3.75  -> "/" sempre dá float

# ---------- 127. Divisão inteira e resto ----------
# //  -> quantas vezes o 5 cabe inteiro no 17 (quociente inteiro)
# %   -> o que sobra dessa divisão (resto)
print("\n--- 127 ---")
print("17 // 5 =", 17 // 5)   # 3  (5 cabe 3 vezes no 17)
print("17 % 5 =", 17 % 5)     # 2  (17 - 3*5 = 2)

# ---------- 128. Potência ----------
# ** -> potência: 2 ** 8 = 2 multiplicado por ele mesmo 8 vezes
print("\n--- 128 ---")
print("2 ** 8 =", 2 ** 8)     # 256
print("5 ** 3 =", 5 ** 3)     # 125

# ---------- 129. Raiz quadrada com ** 0.5 ----------
# Elevar a 0.5 (meio) é o mesmo que tirar a raiz quadrada.
print("\n--- 129 ---")
print("Raiz de 144 =", 144 ** 0.5)   # 12.0

# ---------- 130. Tipo de 10 / 2 ----------
# "/" SEMPRE devolve float, mesmo quando a divisão é exata.
print("\n--- 130 ---")
print(10 / 2, type(10 / 2))   # 5.0 <class 'float'>

# ---------- 131. Tipo de 10 // 2 e 10.0 // 2 ----------
# "//" mantém o tipo: int com int dá int; se um deles for float, dá float.
print("\n--- 131 ---")
print(10 // 2, type(10 // 2))       # 5   <class 'int'>
print(10.0 // 2, type(10.0 // 2))   # 5.0 <class 'float'>

# ---------- 132. Quociente e resto de dois números digitados ----------
# input() sempre devolve TEXTO; int() converte para número inteiro.
print("\n--- 132 ---")
n1 = int(input("Digite o primeiro número: "))
n2 = int(input("Digite o segundo número: "))
print("Quociente inteiro:", n1 // n2)
print("Resto:", n1 % n2)

# ---------- 133. Quadrado e cubo ----------
print("\n--- 133 ---")
num = float(input("Digite um número: "))
print("Quadrado:", num ** 2)
print("Cubo:", num ** 3)

# ---------- 134. Metade, triplo e quadrado ----------
print("\n--- 134 ---")
num = float(input("Digite um número: "))
print("Metade:", num / 2)
print("Triplo:", num * 3)
print("Quadrado:", num ** 2)

# ---------- 135. Idade em meses, semanas e dias ----------
print("\n--- 135 ---")
anos = int(input("Digite sua idade em anos: "))
print("Meses:", anos * 12)
print("Semanas:", anos * 52)
print("Dias:", anos * 365)

# ---------- 136. Total e média de três preços ----------
print("\n--- 136 ---")
p1 = float(input("Preço do produto 1: "))
p2 = float(input("Preço do produto 2: "))
p3 = float(input("Preço do produto 3: "))
total = p1 + p2 + p3
media = total / 3
print("Total:", total)
print("Média:", round(media, 2))   # round(x, 2) -> arredonda para 2 casas

# ---------- 137. Preço com 8% de acréscimo ----------
# 8% = 8/100 = 0.08. Preço + 8% é o mesmo que preço * 1.08.
print("\n--- 137 ---")
preco = float(input("Valor do produto: "))
print("Com 8% de acréscimo:", round(preco * 1.08, 2))

# ---------- 138. Par ou ímpar com % ----------
# Todo número dividido por 2 deixa resto 0 (par) ou 1 (ímpar).
print("\n--- 138 ---")
print("7 % 2 =", 7 % 2)   # 1 -> ímpar
print("8 % 2 =", 8 % 2)   # 0 -> par
print("9 % 2 =", 9 % 2)   # 1 -> ímpar

# ---------- 139. Resto zero = divisível ----------
# Resto 0 significa que a divisão é exata: o número é divisível.
print("\n--- 139 ---")
print("10 % 3 =", 10 % 3)   # 1 -> 10 não é divisível por 3
print("10 % 5 =", 10 % 5)   # 0 -> 10 é divisível por 5
print("10 % 7 =", 10 % 7)   # 3 -> 10 não é divisível por 7

# ---------- 140. Divisão inteira com negativo ----------
# "//" arredonda SEMPRE PARA BAIXO (para o menor número), não "corta" a vírgula.
# -7 / 2 = -3.5 -> para baixo é -4 (e não -3).
# O resto acompanha: -4 * 2 = -8, e -7 - (-8) = 1.
print("\n--- 140 ---")
print("-7 // 2 =", -7 // 2)   # -4
print("-7 % 2 =", -7 % 2)     # 1

# ---------- 141. Dias e horas ----------
print("\n--- 141 ---")
print("Dias em 52 semanas:", 52 * 7)   # 364
print("Horas em 3 dias:", 3 * 24)      # 72