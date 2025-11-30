import os
import sys

# garantir raiz no sys.path
RAIZ_PROJETO = os.path.dirname(os.path.dirname(__file__))
if RAIZ_PROJETO not in sys.path:
    sys.path.append(RAIZ_PROJETO)

from classes.biblioteca import Biblioteca


def main():
    biblioteca = Biblioteca()

    print("=== Sistema de Biblioteca ===")

    while True:
        print("\n--- MENU ---")
        print("1 - Adicionar Livro")
        print("2 - Listar Livros Disponíveis")
        print("3 - Emprestar Livro")
        print("4 - Sair")

        op = input("Escolha uma opção: ")

        if op == "1":
            titulo = input("Título: ")
            autor = input("Autor: ")
            biblioteca.adicionar_livro(titulo, autor)

        elif op == "2":
            biblioteca.listar_disponiveis()

        elif op == "3":
            titulo = input("Nome do livro para emprestar: ")
            biblioteca.emprestar_livro(titulo)

        elif op == "4":
            print("Saindo da biblioteca...")
            break

        else:
            print("Opção inválida!")


if __name__ == "__main__":
    main()
