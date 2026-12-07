from rich import print, inspect 
from avaliacao import Avaliacao 

av1 = Avaliacao("Pedro", "Matemática", 9.5)
av1.nota = 4.5
# av1.set_nota(8.9)


# print(f"{av1.nome} tirou {av1.get_nota()} em {av1.disciplina}")
# inspect(av1, private=True)
print(f"{av1.nome} tirou {av1.nota} em {av1.disciplina}")

