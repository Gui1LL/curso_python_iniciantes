# empresas é uma LISTA [ ], porque guarda várias empresas
# cada empresa é um DICIONÁRIO { }, com pares "chave": valor
empresas = [
    {                                   # índice 0 da lista
        "nome": "Arbeit Studio",        # chave "nome" → valor texto (entre aspas)
        "cidade": "Manaus",             # chave "cidade" → valor texto
        "ramo": "Tecnologia",           # chave "ramo" → valor texto
        "funcionarios": 20,             # chave "funcionarios" → valor número (sem aspas)
        "fundacao": 2020                # última chave: sem vírgula no final
    },                                  # vírgula separa uma empresa da outra
    {                                   # índice 1 da lista
        "nome": "Flexpeak",
        "cidade": "Manaus",
        "ramo": "Ensino",
        "funcionarios": 200,
        "fundacao": 2018
    },
    {                                   # índice 2 da lista
        "nome": "Ulbra",
        "cidade": "Manaus",
        "ramo": "Ensino Superior",
        "funcionarios": 1500,
        "fundacao": 1996
    }                                   # último dicionário: sem vírgula
]

# primeiro o ÍNDICE (qual empresa), depois a CHAVE (qual informação)
print(empresas[1]["nome"])          # Flexpeak → empresa do índice 1, chave "nome"

# só o índice traz o dicionário inteiro da empresa
print(empresas[0])                  # todos os dados da Arbeit Studio

# índice 2 = Ulbra, chave "funcionarios"
print(empresas[2]["funcionarios"])  # 1500

# len conta quantos itens tem na lista (quantas empresas)
print(len(empresas))                # 3