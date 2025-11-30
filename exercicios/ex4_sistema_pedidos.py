import os
import sys

# Garante que a pasta raiz esteja no sys.path
RAIZ_PROJETO = os.path.dirname(os.path.dirname(__file__))
if RAIZ_PROJETO not in sys.path:
    sys.path.append(RAIZ_PROJETO)

from classes.pedido import Pedido


def main():
    pedido = Pedido()

    print("=== Sistema de Pedidos (E-commerce) ===")

    while True:
        nome = input("\nNome do produto (ou 'sair'): ").strip()
        if nome.lower() == "sair":
            break

        preco_str = input("Preço do produto: ").strip()

        try:
            preco = float(preco_str)
        except ValueError:
            print("Preço inválido! Tente novamente.")
            continue

        pedido.adicionar_produto(nome, preco)
        print(f"Produto '{nome}' adicionado com sucesso!")

    pedido.listar_produtos()
    total = pedido.calcular_total()
    print(f"\nValor total do pedido: R$ {total:.2f}")


if __name__ == "__main__":
    main()
