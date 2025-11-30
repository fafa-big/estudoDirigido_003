class Pagamento:
    def __init__(self, usuario, valor):
        self.usuario = usuario
        self.valor = valor
        self.status = "pendente"  # pode ser: pendente, processado

    def processar(self):
        if self.status == "processado":
            print("Pagamento já foi processado antes!")
            return

        if self.valor <= 0:
            print("Valor de pagamento inválido!")
            return

        # adiciona saldo ao usuário
        self.usuario.adicionar_saldo(self.valor)
        self.status = "processado"
        print(f"Pagamento de {self.valor} para {self.usuario.nome} processado com sucesso!")

    def __repr__(self):
        return f"Pagamento(usuario={self.usuario.nome}, valor={self.valor}, status={self.status})"
