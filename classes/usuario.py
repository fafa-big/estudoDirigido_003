class Usuario:
    def __init__(self, nome, email, senha, saldo=0):
        self.nome = nome
        self.email = email
        self.__senha = senha  # senha "privada"
        self.saldo = saldo

    def autenticar(self, email, senha):
        return self.email == email and self.__senha == senha

    def adicionar_saldo(self, valor):
        if valor <= 0:
            print("Valor para adicionar deve ser positivo!")
            return
        self.saldo += valor
        print(f"Saldo de {self.nome} atualizado! Novo saldo: {self.saldo}")

    def __repr__(self):
        return f"Usuario(nome={self.nome}, email={self.email}, saldo={self.saldo})"
