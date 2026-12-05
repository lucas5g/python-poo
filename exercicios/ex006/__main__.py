from rich import print, inspect
from aluno import Aluno
from professor import Professor
from funcionario import Funcionario

a1 = Aluno("Jośe", 17, "Informática", "T01")
a1.fazer_aniversario()
a1.fazer_matricula()

p1 = Professor("Samual", 37, "Biologia", "Mestrado")
p1.fazer_aniversario()
p1.dar_aula()
inspect(p1)
# print('rwerw')

f1 = Funcionario("Cláudia", 27, "Secretária", "Secretaria")
f1.fazer_aniversario()
f1.bater_ponto()
