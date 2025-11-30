class Funcionario:
    def __init__(self, nome, cargo, salario):
        self.nome = nome
        self.cargo = cargo
        self.salario = salario

    def aumentar_salario(self, percentual):
        if percentual <= 0:
            print("Percentual deve ser positivo!")
            return

        aumento = self.salario * (percentual / 100)
        self.salario += aumento
        print(
            f"Salário de {self.nome} aumentado em {percentual:.2f}% "
            f"(+{aumento:.2f}). Novo salário: {self.salario:.2f}"
        )

    def __repr__(self):
        return f"Funcionario(nome={self.nome}, cargo={self.cargo}, salario={self.salario:.2f})"
