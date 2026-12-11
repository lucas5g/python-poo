class Mae:
    def __init__(self, nome = 'Mamãe'):
        self.nome = nome 

    def fazer_pudim(self):
        print(f"{self.nome} faz PUDIM com leite condesando e calda")

    def fritar_coxinha(self):
        print(f"{self.nome} frita COXINHA no óleo de soja")

class Filha(Mae):
    def fazer_pudim(self):
        print(f"{self.nome} faz PUDIM com Leite Ninho com Nutella") 

class Filho(Mae):
    pass 
