from conta_bancaria import ContaBancaria

cc = ContaBancaria(111, 'Lucas de Sousa Assunção', 10_000)

# print("Vou tentar sacar...")
# cc.sacar(5_000)

print("Tentando mudar o nome...")
cc.nome = "Maricota"


print(cc)