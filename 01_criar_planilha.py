import os
import pandas as pd

dados = {
    "ID": list(range(0, 3)),
    "Produto": ["Notebook", "Mouse", "Teclado"],
    "Vendedor": ["Ana", "Carlos", "Kamila"],
    "Quantidade": [2, 10, 5],
    "Preco": [3500, 80, 150],
}

df = pd.DataFrame(dados)
print(df)

os.makedirs("dados", exist_ok=True)   # cria a pasta se não existir
df.to_excel("dados/vendas.xlsx", index=False)

print("Planilha criada em dados/vendas.xlsx")