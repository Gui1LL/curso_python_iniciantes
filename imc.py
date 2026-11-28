peso = float(input("Digite seu peso (kg): ")) #float ACEITA NUMERO COM VIRGULA
altura = float(input("Digite sua altura (m): "))

imc = peso / (altura * altura)

print("Seu IMC é:", round(imc, 2))
