"""A01: complete somente a função. Dados fictícios."""


def itens_disponiveis(equipamentos, limite):
    return [
        equipamento["nome"]
        for equipamento in equipamentos
        if equipamento["quantidade"] >= limite
    ]


equipamentos = [
    {"nome": "Notebook", "quantidade": 3},
    {"nome": "Projetor", "quantidade": 0},
    {"nome": "Cabo", "quantidade": 5},
]

if __name__ == "__main__":
    for registros, limite in [(equipamentos, 1), (equipamentos, 4), ([], 1)]:
        resultado = itens_disponiveis(registros, limite)
        print("Limite", limite, "=>", "PENDENTE" if resultado is None else resultado)
