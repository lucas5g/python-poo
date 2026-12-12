from abc import ABC, abstractmethod

class Arquivo(ABC):
    def  __init__(self, nome, ext, tam):
        self.nome = nome 
        self._extensao = None 
        self.tamanho = tam
        self.extensao = ext

    @abstractmethod
    def abrir(self):
        pass  

    @property 
    def extensao(self):
        return self._extensao 

    @extensao.setter 
    def extensao(self, ext):
        formatos = ['pdf', 'doc', 'docx']
        ext = ext.lower().strip()

        if ext in formatos:
            self._extensao = ext 
        else:
            raise AttributeError("O arquivo está em um formato não suportado")

    @property 
    def nome_completo(self):
        return f"{self.nome}.{self.extensao} ({self.tamanho/1_000_000}MB)"

class PDF(Arquivo):

    def __init__(self, nome, tam):
        super().__init__(nome, 'pdf', tam)

    def abrir(self):
        print(f"Abrindo o arquivo {self.nome_completo} no Adobe Reader") 

class DOC(Arquivo):
    def __init__(self, nome, tam):
        super().__init__(nome, 'docx', tam)
    
    def abrir(self):
        print(f"Abrindo o arquivo {self.nome_completo} no Microsoft Word") 

def abrir_arquivo(arquivo):
    arquivo.abrir()

a1 = DOC("teste", 1_200_000)
a2 = PDF("contrato", 850_000)
# a1.abrir()
abrir_arquivo(a1)
abrir_arquivo(a2)
