from rich import print
from rich.panel import Panel
class Churrasco:
    consumo_padrao = .400
    preco_kg = 82.40

    def __init__(self, titulo, quant):
        self.titulo = titulo 
        self.participantes = quant 

    def __str__(self):
        return f"Esse é {self.titulo} com {self.participantes} pessoas participando."
    
    def calcular_qtd_carne(self):
        return self.participantes * Churrasco.consumo_padrao

    def calcular_custo_total(self):
        return self.calcular_qtd_carne() * Churrasco.preco_kg

    def calcular_custo_individual(self):
        return self.calcular_custo_total() / self.participantes

    def analisar(self):
        conteudo = f"Analisando [green]{self.titulo}[/] com [blue]{self.participantes} convidados[/]"
        conteudo += f"\nCada participante comerá {Churrasco.consumo_padrao}kg e cada kg custa R$ {Churrasco.preco_kg:,.2f}"
        conteudo += f"\nRecomendo [blue]comprar {self.calcular_qtd_carne():.2f}kg[/] de carne"
        conteudo += f"\nO custo total será de [green]R${self.calcular_custo_total():,.2f}[/]"
        conteudo += f"\nCada pessoa pagará [yellow]R${self.calcular_custo_individual():,.2f}[/]"

        painel = Panel(conteudo, title=self.titulo)
        print(painel)
c1 = Churrasco('churrasco1', 1)
c1.analisar()

c2 = Churrasco('Festa do fim de ano', 53)
c2.analisar()