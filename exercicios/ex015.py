class Carteira:

    def __init__(self, saldo):
        self.__saldo = saldo

    def __str__(self):
        return f"Você tem R${self.saldo:,.2f} na carteira"

    @property
    def saldo(self):
        return self.__saldo 


    @saldo.setter
    def saldo(self, saldo):
        raise PermissionError("Você não tem autorização para alterar o saldo desse jeito")
        # self.__saldo = saldo

    def __eq__(self, outro):
        return True if self.__saldo == outro.__saldo else False 

    def __iadd__(self, valor:int|float):
        self.__saldo += valor 
        return self 

    def __isub__(self, valor:int|float):
        self.__saldo -= valor
        return self

    def __le__(self, outro):
        return True if self.__saldo <= outro.__saldo else False 

c1 = Carteira(100)
c2 = Carteira(100)


# c1.saldo = 3000

print(c1)
print(c1 == c2)

c1 += 50
print(c1)
print(c1 >= c2)