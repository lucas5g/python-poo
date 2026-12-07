class Avaliacao:

    def __init__(self, nome, disciplina, nota):
        self.nome = nome 
        self.disciplina = disciplina
        self._nota = nota # Atributo protected (#)

    @property
    def nota(self): # Método Getter
        return self._nota

    
    @nota.setter
    def nota(self, valor): # Método Setter
        if 0 <= valor <= 10 :
            self._nota = valor
        else:
            print("Nota inválida!")



    # #Métodos acessores
    # def get_nota(self): # Método Getter
    #     return self._nota

    # def set_nota(self, valor): #Método Setter
    #     if 0 <= valor <= 10 :
    #         self._nota = valor
    #     else:
    #         print("Nota inválida!")
        

