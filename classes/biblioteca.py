from classes.livro import Livro

class Biblioteca:
    def __init__(self):
        self.livros = []

    def adicionar_livro(self, titulo, autor):
        livro = Livro(titulo, autor)
        self.livros.append(livro)
        print(f"Livro '{titulo}' adicionado à biblioteca!")

    def listar_disponiveis(self):
        print("\n=== Livros Disponíveis ===")
        disponiveis = [livro for livro in self.livros if livro.disponivel]

        if not disponiveis:
            print("Nenhum livro disponível no momento.")
            return

        for i, livro in enumerate(disponiveis, start=1):
            print(f"{i}. {livro.titulo} ({livro.autor})")

    def emprestar_livro(self, titulo):
        for livro in self.livros:
            if livro.titulo.lower() == titulo.lower():
                livro.emprestar()
                return
        print(f"Livro '{titulo}' não encontrado na biblioteca.")
