from classes.item import Item

class Loja:
    def __init__(self, nome):
        self.nome = nome
        self.itens = []  # lista de objetos Item

    def adicionar_item(self, nome, descricao, preco, raridade="comum"):
        item = Item(nome, descricao, preco, raridade)
        self.itens.append(item)
        print(f"Item '{nome}' adicionado à loja '{self.nome}'.")

    def listar_itens(self):
        print(f"\n=== Itens da Loja: {self.nome} ===")
        if not self.itens:
            print("Nenhum item cadastrado.")
            return

        for i, item in enumerate(self.itens, start=1):
            print(f"{i}. {item.nome} - R$ {item.preco:.2f} [{item.raridade}]")
            print(f"   {item.descricao}")

    def encontrar_item(self, nome):
        for item in self.itens:
            if item.nome.lower() == nome.lower():
                return item
        return None

    def vender_item(self, jogador, nome_item):
        item = self.encontrar_item(nome_item)
        if item is None:
            print(f"Item '{nome_item}' não existe na loja.")
            return

        # aqui usamos a regra de negócio do Jogador
        jogador.comprar_item(item.nome, item.preco)
