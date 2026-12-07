from poligono import Poligono, Quadrado
from rich import print, inspect 

q = Quadrado(20)
# inspect(q, methods=True)
print(f"Um quadrado de lado {q.lado} tem perimetro de {q.perimetro()}")
print(f"Um quadrado de lado {q.lado} tem área de {q.area()}")