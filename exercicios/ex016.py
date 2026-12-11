class Porta:
    def abrir(self):
        print("Girar a maçaneta e empurrar/puxar a porta")

class Empresa:
    def abrir(self):
        print("Vá ao portal do empreendedor com toda a documenteção para abrir um CNPJ")

class Ovo:
    def abrir(self):
        print("Quebre a casca com um garfo e separe as partes sobre uma frigideira")

class Pedra:
    pass
    # def abrir(self):
    #     print("pedra")

def tentar_abrir(objeto):
    try:
        objeto.abrir()
    except:
        print(f"Encontrei problemas ao tentar abrir {objeto.__class__.__name__}")
a = Porta()
b = Empresa()
c = Ovo()
d = Pedra()

a.abrir()
b.abrir()
c.abrir()
d.abrir()
# tentar_abrir(a)
# tentar_abrir(b)
# tentar_abrir(c)
# tentar_abrir(d)