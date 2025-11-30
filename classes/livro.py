class Livro:
    def __init__(self, titulo, autor):
        self.titulo = titulo
        self.autor = autor
        self.disponivel = True  # começa disponível

    def emprestar(self):
        if self.disponivel:
            self.disponivel = False
            print(f"O livro '{self.titulo}' foi emprestado com sucesso!")
        else:
            print(f"O livro '{self.titulo}' já está emprestado.")

    def devolver(self):
        self.disponivel = True
        print(f"O livro '{self.titulo}' foi devolvido com sucesso!")

    def __repr__(self):
        status = "Disponível" if self.disponivel else "Indisponível"
        return f"Livro(titulo={self.titulo}, autor={self.autor}, status={status})"
