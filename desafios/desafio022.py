from rich import print 
from rich.panel import Panel
class ControleRemoto:
    canal_min = 1
    canal_max = 5 
    volume_min = 1 
    volume_max = 5

    def __init__(self, canal=1, volume = 2):
        self.canal_atual = canal
        self.volume_atual = volume 
        self.ligado = False 

    def liga_desliga(self):
        self.ligado = not self.ligado
        
    def mostrar_tv(self):
        conteudo = ""
        if not self.ligado:
            conteudo = ":prohibited: [red]A TV está desligada[/]"
        else:
            conteudo = "CANAL  = "
            for canal in range(ControleRemoto.canal_min, ControleRemoto.canal_max + 1):
                if canal == self.canal_atual:
                    conteudo += f"[black on yellow] {canal} [/]"
                else:
                    conteudo += f" {canal} "

            
            conteudo += "\nVolume = "
            for volume in range(ControleRemoto.volume_min, ControleRemoto.volume_max + 1):
                if volume <= self.volume_atual:
                    conteudo += "[black on cyan] ■ [/]"
                else:
                    conteudo += " ■ "

        tv = Panel(conteudo, title="[ TV ]", width=40)
        print(tv)

    def canal_mais(self):
        if self.ligado:
            if self.canal_atual == ControleRemoto.canal_max:
                self.canal_atual = ControleRemoto.canal_min
            else:
                self.canal_atual += 1
    
    def canal_menos(self):
        if self.ligado:
            if self.canal_atual == ControleRemoto.canal_min:
                self.canal_atual = ControleRemoto.canal_max
            else:
                self.canal_atual -= 1


    def volume_mais(self):
        if self.ligado:
            if self.volume_atual != ControleRemoto.volume_max:
                self.volume_atual += 1

    def volume_menos(self):
        if self.ligado:
            if self.volume_atual != ControleRemoto.volume_min:
                self.volume_atual -= 1

c = ControleRemoto()

while True:
    c.mostrar_tv()
    comando = str(input(f"< CH{c.canal_atual} > - VOL{c.volume_atual} + "))

    match comando:
        case '0':
            break
        case '@':
            c.liga_desliga()
        case '>':
            c.canal_mais()
        case '<':
            c.canal_menos()

        case '+':
            c.volume_mais()
        case '-':
            c.volume_menos()
