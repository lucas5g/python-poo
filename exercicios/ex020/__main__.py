import peewee

db = peewee.SqliteDatabase('cad.db')

class Pessoa(peewee.Model): 
    nome = peewee.CharField(max_length=40, unique=True, null=False)
    bairro = peewee.CharField(max_length=10)

    class Meta:
        database = db
        table_name = 'pessoas'
        
# db.connect()
db.create_tables([Pessoa])

#Inclusão de Pessoas 
try:
    with db.connection_context():
        nova, status = Pessoa.get_or_create(nome='Lucas', bairro='Centro')

        if status:
            print("Nova pessoa cadastrada com sucesso!")
        else:
            print("Pessoa já cadastrada no banco de dados.")
except Exception as erro:
    print(f"Falha ao cadastrar pessoa: {erro}")
        
# Alteração de Dados
try:
    with db.connection_context():    
        pessoa = Pessoa.get_by_id(2)
        pessoa.nome = 'Lucas Silva'
        pessoa.save()
        print("Dados alterados com sucesso!")
except Pessoa.DoesNotExist:
    print("Pessoa não encontrada.")

# Exclusão de Dados 
try:
    with db.connection_context():
        pessoa = Pessoa.get_by_id(1)
        pessoa.delete_instance()
except Pessoa.DoesNotExist:
    print("Pessoa não encontrada.")

# Listagem de Pessoas 
galera = Pessoa.select()
# galera = Pessoa.select().where(Pessoa.nome == 'Lucas')

if not galera.exists():
    print("Nenhuma pessoa encontrada.")
else:
    for p in galera:
        print(f"{p.nome} mora em {p.bairro}")

        