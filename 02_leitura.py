import pandas as pd

# Leitura (NÃO comentar)
df = pd.read_excel("dados/vendas.xlsx")

# print(df.head())
# linhas, colunas = df.shape
# print(f"A planilha tem {linhas} linhas e {colunas} colunas")
# df.info()

# Selecionando
# print(df["Produto"])
# print(df[["Produto", "Preco"]])
# print(df.loc[0, "Produto"])
# print(df.iloc[0, 1])
# maior_preco = df.loc[df["Preco"] > 500]
# print(f"Os maiores preços são: \n{maior_preco}")

# Cópia, nova coluna e alteração
# editado = df.copy()
# editado["Status"] = "Concluido"
# editado["Total"] = editado["Quantidade"] * editado["Preco"]
# editado.loc[0, "Preco"] = 3800
# editado.loc[editado["Produto"] == "Mouse", "Preco"] = 100
# print(editado)

# Nova venda (ID e Total automáticos)
nova_venda = pd.DataFrame([{
    "ID": df["ID"].max() + 1,
    "Produto": "Notebook Gamer",
    "Preco": 5500,
    "Quantidade": 25,
    "Vendedor": "Vivi",
}])

nova_venda["Total"] = nova_venda["Preco"] * nova_venda["Quantidade"]

df = pd.concat([df, nova_venda], ignore_index=True)
df.to_excel("dados/vendas_novas2.xlsx", index=False)

print(df)