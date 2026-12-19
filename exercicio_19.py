# 1. PREPARAR — antes do laço
soma = 0

# 2. REPETIR — uma volta por número da expressão
for i in range(500, -1, -50):
    soma += i          # acumular

# 3. MOSTRAR — depois do laço, uma vez só
print(soma)