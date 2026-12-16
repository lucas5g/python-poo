from abc import ABC, abstractmethod 
import re 

class Validador(ABC):

    @abstractmethod
    def validar(self, valor):
        pass

class Usuario(Validador):
    def validar(self, valor):
        regex  = r"^[a-z0-9_]{5,20}$"
        return True if re.fullmatch(regex, valor) else False

class Email(Validador):
    def validar(self, valor):
        regex  = r"^[a-z0-9._%+-]+@[a-z0-9.-]+\.[a-z0-9]{2,}$"
        return True if re.fullmatch(regex, valor) else False

class Senha(Validador):
    def validar(self, valor):
        regex  = r"^(?=.*[A-Z])(?=.*[a-z])(?=.*\d)(?=.*[@!#$%?]).{8,}$"
        return True if re.fullmatch(regex, valor) else False

def validar_dado(validador, valor):
    resultado = validador.validar(valor)
    print(f"Valor: {valor} é válido? {'SIM' if resultado else 'NÃO'}")

validar_dado(Usuario(), 'Lucas@2000')
validar_dado(Usuario(), 'lucas_2000')
validar_dado(Email(), "lucas@gmail.com")
validar_dado(Senha(), "senha@123")
validar_dado(Senha(), "Sen12@")
validar_dado(Senha(), 'ABCa123!@#')
# Usuario().validar("lucas")