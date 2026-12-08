from hashlib import sha256

class ContaBancaria:

    def __init__(self, id, nome, saldo= 0, chave = None):
        self._id = id
        self._titular = nome
        self.__saldo = saldo

        if chave is None:
            chave = self.pede_senha()

        self.__hash = sha256(chave.encode()).hexdigest()

        print(f"Conta {self._id} criada com sucesso. Saldo atual de R${self.__saldo:,.2f}")

    def __str__(self):
        return f"Estado atual de conta: {self.__dict__}"

    def pede_senha(self):
        from pwinput import pwinput 
        while True:
            senha = str(pwinput("Senha: ")).strip()
            if len(senha) >= 6:
                break

        return senha 

    def validar_senha(self, chave):
        usuario = sha256(chave.encode()).hexdigest()

        if usuario == self.__hash:
            return True 

        return False 


    def depositar(self, valor):
        valor = abs(valor)
        self.__saldo += valor
        print(f"Depósito de R${valor:,.2f} autorizado na conta {self.id}")

    def sacar(self, valor, chave=None):
        valor = abs(valor)


        if chave is None:
            chave = self.pede_senha()
            

        if self.validar_senha(chave) is False:
            print("Saque NEGADO. Senha inválida!")
            return

        if valor > self.__saldo:
            print(f"Saque NEGADO de R${valor:,.2f} na conta {self._id}: SALDO INSUFICIENTE")

        else:
            self.__saldo -= valor
            print(f"Saque de R${valor:,.2f} autorizado na conta {self._id}")

    @property
    def nome(self):
        return self._titular

    @nome.setter
    def nome(self, novo_nome):
        chave = self.pede_senha()

        if self.validar_senha(chave) is False:
            print("Operação cancelada. Senha inválida!")
            return


        self._titular = novo_nome 


        

