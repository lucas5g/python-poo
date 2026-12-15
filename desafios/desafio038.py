from abc import ABC, abstractmethod 
import re 

class Validador(ABC):

    @abstractmethod
    def validar(self, valor):
        pass

class Usuario(Validador):
    def validar(self, valor):
        regex  = r"^[a-z0-9_]{5, 20}$"
        return True if re.fullmatch(regex, valor) else False

class Email(Validador):
    def validar(self, valor):
        regex  = r"^[a-z0-9._%+-]+@[a-z0-9.-]+\.[a-z0-9]{2,}$"
        return True if re.fullmatch(regex, valor) else False

class Senha(Validador):
    def validar(self, valor):
        regex  = r""
        return True if re.fullmatch(regex, valor) else False


Usuario().validar("lucas")