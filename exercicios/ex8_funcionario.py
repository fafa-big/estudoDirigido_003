import os
import sys

# garantir raiz do projeto no sys.path
RAIZ_PROJETO = os.path.dirname(os.path.dirname(__file__))
if RAIZ_PROJETO not in sys.path:
    sys.path.append(RAIZ_PROJETO)

from classes.funcionario import Funcionario


def main():
    print("=== Gestão de Funcionário ===")

    nome = input("Nome do funcionário: ")
    cargo = input("Cargo: ")
    salario_inicial = float(input("Salário inicial: "))

    func = Funcionario(nome, cargo, salario_inicial)

    print("\nFuncionário criado:")
    print(func)

    while True:
        print("\n--- MENU ---")
        print("1 - Aumentar salário")
        print("2 - Mostrar dados do funcionário")
        print("3 - Sair")

        op = input("Escolha uma opção: ")

        if op == "1":
            percentual = float(input("Percentual de aumento (%): "))
            func.aumentar_salario(percentual)

        elif op == "2":
            print(func)

        elif op == "3":
            print("Saindo da gestão de funcionário...")
            break

        else:
            print("Opção inválida! Tente novamente.")


if __name__ == "__main__":
    main()
