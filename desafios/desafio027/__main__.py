from rich import inspect, print
from personagem_rpg import Guerreiro, Mago

p1 = Guerreiro("Naruto", 100)
p2 = Mago("Gandalf", 100)

p1.atacar(p2, 100)
p2.atacar(p1, 200)

p1.receber_dano(10)
# inspect(p1, methods=True)