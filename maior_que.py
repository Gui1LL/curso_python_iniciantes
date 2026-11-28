numero = int(input("Digite um número: ")) #SEMPRE USAR int...

if numero > 0: #LEMBRE-SE DE USAR ":"
    print("O numero é maior que zero")
elif numero <0: #elif PARA ECONOMIZAR PROCESSAMENTO
    if numero < 0:
        print("é menor que zero")
    else:
        print("é zero")