class ContaBancaria:
    """
    Cria uma conta bancária e permite fazer saques e depósitos
    """
    def __init__(self, id, nome, saldo=0):
        self.id = id # público
        self._titulor = nome  # protegido (#)
        self.__saldo = saldo # privado (-)
        print(f"Conta {self.id} criada com sucesso. Saldo atual de R${self.__saldo: ,.2f}")

    def __str__(self):
        return f"Estado atual da conta: {self.__dict__}"
        # return f"A conta {self.id} de {self.titulor} tem R${self.saldo:,.2f} de saldo."

    def depositar(self, valor):
        valor = abs(valor)
        self.__saldo += valor

    def sacar(self, valor):
        valor = abs(valor)
        if valor > self.__saldo:
            print(f"Saque NEGADO de R${valor:,.2f} na conta {self.id}: SALDO INSUFICIENTE")
            return 

        self.__saldo -= valor
        print(f"Saque de R${valor:,.2f} autorizado na conta {self.id}")
