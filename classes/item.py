class Item:
    def __init__(self, nome, descricao, preco, raridade="comum"):
        self.nome = nome
        self.descricao = descricao
        self.preco = preco
        self.raridade = raridade

    def __repr__(self):
        return (
            f"Item(nome={self.nome}, preco={self.preco}, "
            f"raridade={self.raridade})"
        )
