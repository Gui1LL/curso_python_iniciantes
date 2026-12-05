numero = int(input("Digite um valor: "))

print("Contagem:", end=" ")
for i in range(1, numero + 1):
    print(i, end=" ")
else:
    print("Acabou!")