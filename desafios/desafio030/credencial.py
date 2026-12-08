from hashlib import sha256

class Credencial:
    def __init__(self):
        self.__hash = None

    @property
    def senha(self):
        return self.__hash
        
    
    @senha.setter
    def senha(self, chave):
        if len(chave) > 0:
            self.__hash = sha256(chave.encode('utf-8')).hexdigest()

    def validar(self, chave):
        usuario = sha256(chave.encode('utf-8')).hexdigest()

        if usuario == self.__hash:
            print("Senha confere!")
            return True 

        print("Senha não bate!")
        return False