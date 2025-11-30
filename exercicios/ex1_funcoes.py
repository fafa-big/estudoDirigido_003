# Exercício 1 - Funções soltas (sem POO)

def adicionar_estoque(produto, qtd):
    produto["quantidade"] += qtd


def remover_estoque(produto, qtd):
    if produto["quantidade"] >= qtd:
        produto["quantidade"] -= qtd
    else:
        print("Quantidade insuficiente para remover!")


def valor_total(produto):
    return produto["quantidade"] * produto["preco"]


# ---------- TESTE ----------

produto = {
    "nome": "Maçã",
    "quantidade": 10,
    "preco": 3.50
}

print(f"Produto inicial: {produto}")

adicionar_estoque(produto, 5)
print(f"Apos adicionar: {produto}")

remover_estoque(produto, 3)
print(f"Apos remover: {produto}")

total = valor_total(produto)
print(f"Valor total do estoque: R$ {total:.2f}")
