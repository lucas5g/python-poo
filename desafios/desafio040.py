class Usuario:
    def __init__(self, nome, email):
        self.nome = nome 
        self.email = email 

class Aluno:
    def __init__(self, nome, curso, serie):
        self.nome = nome 
        self.curso = curso 
        self.serie = serie 

class Json:
    pass

class Xml:
    ...

def exportar(formato, dados):
    print(f"Exportando dados de {dados} para JSON")

u = Usuario("José", "jjsilva@hotmail.com")
a = Aluno("Maria", "admin")