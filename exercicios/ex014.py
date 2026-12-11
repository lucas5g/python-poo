from functools import singledispatchmethod

class Analisar():

    @singledispatchmethod
    def analisar(self, valor):
        print(f"Não foi possível analisar o valor {valor}")

    @analisar.register
    def _(self, valor:int):
        print(f"{valor} é um número Inteiro")

    @analisar.register
    def _(self, valor:float):
        print(f"{valor} é um número com ponto flutuante (Real)")

    @analisar.register
    def _(self, valor:str):
        print(f"{valor} é uma cadeia de caracteres")

    @analisar.register
    def _(self, valor:tuple|list|dict):
        print(f"{valor} é uma coleção")

x = Analisar()
# x.analisar(3)
# x.analisar(8.5)
x.analisar(max([6, 9, 2]))