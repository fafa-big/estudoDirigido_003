import os
import sys

# garantir raiz no sys.path
RAIZ_PROJETO = os.path.dirname(os.path.dirname(__file__))
if RAIZ_PROJETO not in sys.path:
    sys.path.append(RAIZ_PROJETO)

from classes.usuario import Usuario
from classes.pagamento import Pagamento


def main():
    print("=== Sistema de Pagamentos ===")

    nome = input("Nome do usuário: ")
    email = input("Email do usuário: ")
    senha = input("Senha do usuário: ")

    usuario = Usuario(nome, email, senha)

    print(f"\nUsuário criado: {usuario}")

    valor = float(input("\nValor do pagamento para adicionar ao saldo: "))

    pagamento = Pagamento(usuario, valor)

    print("\nProcessando pagamento...")
    pagamento.processar()

    print("\nEstado final:")
    print("Usuário:", usuario)
    print("Pagamento:", pagamento)


if __name__ == "__main__":
    main()
