from rich import print 
from rich.panel import Panel 

class Mensagem:
    def __init__(self, msg='', tipo="aviso", icone=":speech_balloon:"):
        self._mensagem = msg 
        self._tipo = tipo 
        self._icone = icone 

    def mostrar(self):
        msg = Panel(self._mensagem, title=f"{self._icone} {self._tipo.upper()} {self._icone}", style="#ffffff on #000000", width=50)
        print(msg)

class Alerta(Mensagem):

    def __init__(self, msg=''):
        super().__init__(msg, tipo="alerta", icone=":warning:")

    def mostrar(self):
        msg = Panel(self._mensagem, title=f"{self._icone} {self._tipo.upper()} {self._icone}", style="#000000 on #fffc1b", width=50)
        print(msg)

class Erro(Mensagem):

    def __init__(self, msg=''):
        super().__init__(msg, "erro", ":prohibited:")

    def mostrar(self):
        msg = Panel(self._mensagem, title=f"{self._icone} {self._tipo.upper()} {self._icone}", style="#ffff00 on #880000", width=50)
        print(msg)
 


    
m1 = Alerta("Olá, Mundo!")
m1.mostrar() 


m2 = Erro("Olá, Mundo!")
m2.mostrar()

Alerta("Deu ruim...").mostrar()