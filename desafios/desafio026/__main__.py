from rich import inspect
from funcionario import FuncionarioHorista, FuncionarioMensalista


f1 = FuncionarioHorista("José da Silva", 12, 190)
f1.calcular_salario()
f1.analisar_salario()

f2 = FuncionarioMensalista("Maria de Souza", 9200)
f2.calcular_salario()
f2.analisar_salario()

# inspect(f1)