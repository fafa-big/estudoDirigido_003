import os
import sys

# Garante que a pasta raiz esteja no sys.path
RAIZ_PROJETO = os.path.dirname(os.path.dirname(__file__))
if RAIZ_PROJETO not in sys.path:
    sys.path.append(RAIZ_PROJETO)

from classes.jogador import Jogador


def main():
    print("=== Gestão de Jogador de Jogo ===")
    nome = input("Nome do jogador: ")
    saldo_inicial = float(input("Saldo inicial: "))

    jogador = Jogador(nome, saldo_inicial)

    while True:
        print("\n--- MENU JOGADOR ---")
        print("1 - Adicionar saldo")
        print("2 - Comprar item")
        print("3 - Listar itens")
        print("4 - Mostrar status")
        print("5 - Sair")

        op = input("Escolha uma opção: ")

        if op == "1":
            valor = float(input("Valor para adicionar: "))
            jogador.adicionar_saldo(valor)

        elif op == "2":
            item = input("Nome do item: ")
            preco = float(input("Preço do item: "))
            jogador.comprar_item(item, preco)

        elif op == "3":
            jogador.listar_itens()

        elif op == "4":
            print(jogador)

        elif op == "5":
            print("Saindo da gestão do jogador...")
            break

        else:
            print("Opção inválida, tente novamente.")


if __name__ == "__main__":
    main()
