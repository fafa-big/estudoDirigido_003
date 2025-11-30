class Produto:
    def __init__(self, nome, quantidade, preco):
        self.nome = nome
        self.quantidade = quantidade
        self.preco = preco

    def adicionar(self, qtd):
        self.quantidade += qtd

    def remover(self, qtd):
        if self.quantidade >= qtd:
            self.quantidade -= qtd
        else:
            print("Quantidade insuficiente para remover!")

    def valor_total(self):
        return self.quantidade * self.preco

    def __repr__(self):
        return f"Produto(nome={self.nome}, quantidade={self.quantidade}, preco={self.preco})"
