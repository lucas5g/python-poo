from credencial import Credencial

senha = "vida"

c = Credencial()
c.senha = str(input("Digite sua senha: "))
print(c.senha)

c.validar(senha)