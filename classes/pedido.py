class Pedido:
    def __init__(self):
        self.produtos = []  # lista de tuplas (nome, preço)

    def adicionar_produto(self, nome, preco):
        self.produtos.append({"nome": nome, "preco": preco})

    def listar_produtos(self):
        if not self.produtos:
            print("Nenhum produto no pedido.")
            return

        print("\n=== Produtos no Pedido ===")
        for i, produto in enumerate(self.produtos, start=1):
            print(f"{i}. {produto['nome']} - R$ {produto['preco']:.2f}")

    def calcular_total(self):
        return sum(produto["preco"] for produto in self.produtos)

    def __repr__(self):
        return f"Pedido(qtd_produtos={len(self.produtos)})"
