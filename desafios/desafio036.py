import locale 
from abc import ABC, abstractmethod

class Pagamento(ABC):
    def __init__(self):
        self._valor = None 

    @property 
    def valor(self):
        return self._valor

    @valor.setter
    def valor(self, valor: float):
        if valor > 0:
            self._valor = valor 
        else:
            raise ValueError(f"O pagamento só pode ser efetuado para valores positivos.")
        

    @property
    def fvalor(self):
        locale.setlocale(locale.LC_ALL, 'pt_BR.UTF-8')
        return locale.currency(self._valor, grouping=True)

    @abstractmethod
    def pagar(self, valor:float):
        pass

class Boleto(Pagamento):
    def pagar(self, valor:float):
        try:           
            self.valor = valor  
            print(f"Pagamento CONFIRMADO de {self.fvalor} via Boleto.")
        except Exception as e:
            print(f"Falha no pagamento de {self.fvalor} via Boleto!")


class Pix(Pagamento):
    def pagar(self, valor:float):
        try:           
            self.valor = valor  
            print(f"Pagamento CONFIRMADO de {self.fvalor} via Pix.")
        except Exception as e:
            print(f"Falha no pagamento de {self.fvalor} via Pix!")
  

class CartaoCredito(Pagamento):
    def pagar(self, valor:float):
        try:           
            self.valor = valor  
            print(f"Pagamento CONFIRMADO de {self.fvalor} via Cartão de Crédito.")
        except Exception as e:
            print(f"Falha no pagamento de {self.fvalor} via Cartão de Crédito!")

def finalizar_compra(tipo_pag: Pagamento, valor:float):
    tipo_pag.pagar(valor)

# p1 = Pix()
# p1.valor = 2_838_523.85
# print(p1.fvalor)
# p1.pagar(800)
# p1.pagar(2800)
finalizar_compra(Pix(), 1500)
finalizar_compra(CartaoCredito(), 9540.84)
finalizar_compra(Boleto(), 439.23)