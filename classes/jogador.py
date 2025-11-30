class Jogador:
    def __init__(self, nome, saldo=0):
        self.nome = nome
        self.saldo = saldo
        self.itens = []

    def adicionar_saldo(self, valor):
        if valor <= 0:
            print("Valor para adicionar deve ser positivo!")
            return
        self.saldo += valor
        print(f"Saldo atualizado! Novo saldo de {self.nome}: {self.saldo}")

    def comprar_item(self, item, preco):
        if preco <= 0:
            print("Preço inválido!")
            return

        if self.saldo >= preco:
            self.saldo -= preco
            self.itens.append(item)
            print(f"{self.nome} comprou '{item}' por {preco}. Saldo restante: {self.saldo}")
        else:
            print(f"Saldo insuficiente! {self.nome} tem {self.saldo} e o item custa {preco}.")

    def listar_itens(self):
        if not self.itens:
            print(f"{self.nome} ainda não possui itens.")
            return

        print(f"Itens de {self.nome}:")
        for i, item in enumerate(self.itens, start=1):
            print(f"{i}. {item}")

    def __repr__(self):
        return f"Jogador(nome={self.nome}, saldo={self.saldo}, itens={self.itens})"
