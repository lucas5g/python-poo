from transporte import Moto, Caminhao, Drone
from rich.table import Table 
from rich import print

dist = 80
# entrega = Moto(dist)
# entrega = Caminhao(dist)
# entrega = Drone(dist)
# print(f"Frete de {type(entrega).__name__} em {dist}km = {entrega.calcular_frete()}")

viagem = [Moto(dist), Caminhao(dist), Drone(dist)]

tabela = Table(title="Tabela de Fretes")
tabela.add_column("Distância")
tabela.add_column("Tipo")
tabela.add_column("Frete")

for item in viagem:
    tabela.add_row(f"{dist}km", f"{type(item).__name__}", f"{item.calcular_frete()}")


print(tabela)