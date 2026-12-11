from abc import ABC, abstractmethod

class Animal(ABC):
    def __init__(self, nome=''):
        self.nome = nome 

    @abstractmethod
    def emitir_som(self):
        print(f"{self.nome} é {self.__class__.__name__} e está emitindo um som.")

class Pato(Animal): 
    def emitir_som(self):
        print(f"{self.nome} acabou de dizer 'QUACK! QUACK!'")

class Cachorro(Animal):
    def emitir_som(self):
        print(f"{self.nome} acabou de dizer 'AU! AU! AU!")
class Gato(Animal):
    def emitir_som(self):
        print(f"{self.nome} acabou de dizer 'MIAU! MIAU!")

class Galinha(Animal):
    pass 


class Spitz(Cachorro):
    def emitir_som(self):
        print(f"{self.nome} acabou de dizer 'HOW! HOW!")

class PitBull(Cachorro):
    def emitir_som(self):
        print(f"{self.nome} acabou de dizer 'RUF! RUF! RUF!")