from datetime import date

hoje = date.today()


teste = (hoje.month, hoje.day) <= (12, 1)

print(teste)