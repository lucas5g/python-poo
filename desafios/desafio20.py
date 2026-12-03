from rich import print 
from rich.panel import Panel 

class Gamer:
    def __init__(self, nome, nick):
        self.nome = nome
        self.nick = nick
        self.favoritos = list()

    def add_favoritos(self, game):
        self.favoritos.append(game) 
        self.favoritos = sorted(self.favoritos, key=str.lower)

    def status(self):
        conteudo = f"Normal real: {self.nome}"
        painel = Panel(conteudo, title="Status")
        print(painel)

    def ficha(self):
        conteudo = f"Nome real: [black on white]{self.nome}{self.nome}[/]"
        conteudo += "\nJogos favoritos: \n"
        for num, game in enumerate(self.favoritos):
            conteudo += f":video_game: {game}\n"

        painel = Panel(conteudo, title=f"Jogador <{self.nick}>", width=60)

        print(painel)

j1 = Gamer("Fabrício da Silva", "detonator2025")
j1.add_favoritos("Mario Bros.")
j1.add_favoritos("GTA 1")
j1.ficha()