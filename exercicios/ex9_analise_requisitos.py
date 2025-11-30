import os
import sys

# garantir raiz do projeto no sys.path
RAIZ_PROJETO = os.path.dirname(os.path.dirname(__file__))
if RAIZ_PROJETO not in sys.path:
    sys.path.append(RAIZ_PROJETO)

from classes.jogador import Jogador
from classes.loja import Loja


def main():
    print("=== Sistema de Loja de Itens de Jogo (Exercício 9) ===")

    # cria jogador
    nome_jogador = input("Nome do jogador: ")
    saldo_inicial = float(input("Saldo inicial do jogador: "))
    jogador = Jogador(nome_jogador, saldo_inicial)

    # cria loja e adiciona alguns itens
    loja = Loja("Loja do Reino")

    loja.adicionar_item(
        "Espada de Ferro",
        "Uma espada simples, porém confiável.",
        50,
        raridade="comum"
    )

    loja.adicionar_item(
        "Armadura de Dragão",
        "Armadura lendária forjada com escamas de dragão.",
        300,
        raridade="lendária"
    )

    loja.adicionar_item(
        "Poção de Cura",
        "Restaura parte da sua vida.",
        20,
        raridade="raro"
    )

    while True:
        print("\n--- MENU ---")
        print("1 - Ver saldo e itens do jogador")
        print("2 - Listar itens da loja")
        print("3 - Comprar item")
        print("4 - Adicionar saldo")
        print("5 - Sair")

        op = input("Escolha uma opção: ")

        if op == "1":
            print(f"\nJogador: {jogador.nome}")
            print(f"Saldo: {jogador.saldo}")
            jogador.listar_itens()

        elif op == "2":
            loja.listar_itens()

        elif op == "3":
            nome_item = input("Nome exato do item para comprar: ")
            loja.vender_item(jogador, nome_item)

        elif op == "4":
            valor = float(input("Valor para adicionar ao saldo: "))
            jogador.adicionar_saldo(valor)

        elif op == "5":
            print("Saindo do sistema de loja...")
            break

        else:
            print("Opção inválida! Tente novamente.")


if __name__ == "__main__":
    main()
