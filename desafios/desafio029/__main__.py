from rich import print
from diario import  Diario

meudiario = Diario()

meudiario.escrever("Essa é a primeira mensagem")
meudiario.escrever("Estou aprendendo Python")

nova_senha = 'teste123'
meudiario.senha = nova_senha

try:
    meudiario.ler(nova_senha)
except Exception as e:
    print(f"[red]Erro: {e}[/]")