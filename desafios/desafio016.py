from rich import inspect, print

class Funcionario:

    def __init__(self, nome, setor, cargo):
        self.nome = nome
        self.setor = setor
        self.cargo = cargo
    
    def apresentacao(self):
        return f":handshake: Olá, meu nome é {self.nome}, trabalho no setor de {self.setor} como {self.cargo}"



c1 = Funcionario("Maria", "Administração", "Diretora")
c2 = Funcionario("José", "TI", "Desenvolvedor")
print(c1.apresentacao())
print(c2.apresentacao())
# inspect(c1)
