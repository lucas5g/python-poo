from abc import ABC, abstractmethod
from datetime import date 

class Pessoa(ABC):
    def __init__(self, nome, nascimento):
        self._nome = None 
        self._nascimento = nascimento 

    @property
    def nascimento(self):
        return self._nascimento 

    @nascimento.setter 
    def nascimento(self, ano):
        if 1900 <= ano <= date.today().year:
            self._nascimento = ano
        
        raise ValueError(f"Ano {ano} inválido.")

    @property
    def idade(self):
        return date.today().year - self._nascimento

    @idade.setter
    def idade(self, valor):
        raise PermmissionError("Você não pode alterar a idade, mude o ano de nascimento.")

class Aluno(Pessoa):
    cursos_oficiais = ['ADM', 'ADS', 'ENGENHARIA', 'CONTABILIDADE']

    def __init__(self, nome, nascimento, curso):
        super().__init__(nome, nascimento)
        self._curso = None
        self.curso = curso


    @property
    def curso(self):
        return self._curso

    @curso.setter
    def curso(self, nome_curso):
        if nome_curso in Aluno.cursos_oficiais:
            self._curso = nome_curso 
        else:
            raise ValueError(f"Curso {nome_curso} não está na lista de cursos oficiais")

    @classmethod
    def add_curso(cls, nome_curso):
        nome_curso = nome_curso.strip().upper()

        if 3 <= len(nome_curso) <= 5:
            cls.cursos_oficiais.append(nome_curso) 
        else:
            raise ValueError("Nome de curso fora do padrão.")