import os
import sys

# Garante que a pasta raiz esteja no sys.path
RAIZ_PROJETO = os.path.dirname(os.path.dirname(__file__))
if RAIZ_PROJETO not in sys.path:
    sys.path.append(RAIZ_PROJETO)

from classes.usuario import Usuario


def main():
    usuario1 = Usuario("Ana", "ana@example.com", "123")
    usuario2 = Usuario("Fabrício", "fabricio@example.com", "senha123")

    print(usuario1)
    print(usuario2)

    print("\nTentando login correto para usuário1:")
    print(usuario1.autenticar("ana@example.com", "123"))

    print("\nTentando login incorreto para usuário2:")
    print(usuario2.autenticar("fabricio@example.com", "errado"))


if __name__ == "__main__":
    main()
