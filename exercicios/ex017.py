class Numero:
    def __init__(self, valor:int|float = 0 ):
        self.valor = valor

    def dobrar(self, valor:int|float = 0 ):
        return valor 


    def __str__(self):
        return f"Tenho o valor {self.valor} dentro do Número"

class Texto: 
    def __init__(self, txt:str=""):
        self.texto = txt

    def dobrar(self, valor):
        pass 

    def __str__(self):
        return f"Tenho e text {self.texto} dentro do Texto"

class Lista:
    def __init__(self, lista):
        self.valores = lista 

    def dobrar(self):
        for item in self.lista:
            item.dobrar()


class Lista:
    def __init__(self, lista:list):
        self.lista = lista
    def __str__(self):
        return f"Tenho uma lista com {len(self.lista)} elementos"

    def dobrar(self):
        pass 

class Papel:
    def __init__(self):
        self.dobrado = False 

    def dobrar(self):
        pass 

    def __str__(self):
        return f"O papel está dobrado? {self.dobrado}"

class Casa:
    def __init__(self):
        pass

a = Numero(20)
b = Texto("Gafanhoto")
c = Lista([1, 2, 3])
d = Papel()
e = Casa()

print(a)
print(b)
print(c)
print(d)
print(e)