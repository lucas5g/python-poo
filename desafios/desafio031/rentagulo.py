class Retangulo:
    def __init__(self, base=1, altura=1):
        self._base = None 
        self._altura = None 
        self._area = None 

        self.base = base 
        self.altura = altura

    
    @property
    def base(self):             
        return self._base 

    @base.setter
    def base(self, valor):
        if not isinstance(valor, float) and not isinstance(valor, int):
            raise TypeError("O valor da base deve ser um número")

        if valor < 0:
            raise ValueError("Valor inválido para a base")

        self._base = valor
  
    @property
    def altura(self):
        return self._altura 

    @altura.setter
    def altura(self, valor):
        if not isinstance(valor, (int, float)):
            raise TypeError("O valor da altura deve ser um número")
        if valor < 0:
            raise ValueError("VAlor inválido para a altura")
        self._altura
        self._altura = valor

    @property
    def area(self):
        self._area = self.base * self.altura
        return self._area

    @area.setter
    def area(self):
        raise PermissionError("Área não pode ser configurada desse jeito.") 

    @property
    def medidas(self):
        return f"Base = {self.base} \nAltura = {self.altura}\nÁrea = {self.area}"

    @medidas.setter
    def medidas(self, valores:list):
        if not isinstance(valores, tuple):
            raise TypeError("As medidas devem ser informadas dentro de uma tupla")
        
        if len(valores) != 2:
            raise SyntaxError("Informe uma tupla com apenas dois valores numéricos") 
        
        if isinstance(valores[1], float) or isinstance(valores[1], int):
            self.altura = valores[1]

        TypeError("A altura deve ser um número")