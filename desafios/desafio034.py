from abc import ABC
class Funcionario(ABC):
    def __init__(self, nome, salario:float = 1_621):
        self.nome = nome 
        self.__salario = salario

    @property
    def salario(self):
        return self.__salario 

    @salario.setter 
    def salario(self, valor):
        if valor is None: 
            raise ValueError("Impossível reajustar o salário desse jeito!")
        
        if valor >= self.__salario:
            self.__salario = valor 

        else:
            raise ValueError("Você não pode reduzir o salário de um funcionário.")

    def __str__(self): 
        return f"{self.nome} ganha R$ {self.salario:,.2f} e por ser {self.__class__.__name__} o bônus será de R$ {self.calcular_bonus():,.2f}"

class Desenvolvedor(Funcionario):
    def calcular_bonus(self):
        return self.salario * 0.10

class Designer(Funcionario):
    def calcular_bonus(self):
        return self.salario * 0.08

class Gerente(Funcionario):
    def calcular_bonus(self):
        return self.salario * 0.15

# f = Designer("Ana", 12_000)
# f = Desenvolvedor("Pedro", 8_000)
# f = Gerente("Pedro", 8_000)
# try:
#     f.salario = 2_000
# except Exception as e:
#     print(f"ERRO: {e}")

# print(f)
funcionarios = [
    Desenvolvedor("Pedro", 18_000),
    Designer("José", 25_000),
    Gerente("Mariana", 45_000)
]

for f in funcionarios:
    print(f)
