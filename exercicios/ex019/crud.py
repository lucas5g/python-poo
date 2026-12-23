import sqlite3

NOME_BANCO = 'exercicios/ex019/cadastro.db'

def criar_banco():
    try:
        with sqlite3.connect(NOME_BANCO) as db:
            cursor = db.cursor() 
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS pessoas (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nome TEXT NOT NULL,
                    altura REAL NOT NULL
                )
            ''')
        return True 
    except sqlite3.Error as erro:
        print(f"Falha na criação do banco: {erro}")
        return False
    
def cadastro_em_massa():
    cad_pessoas = [
        (1, 'Gustavo', 1.75),
        (2, 'Maria', 1.65),
        (3, 'João', 1.80),
        (4, 'Ana', 1.70),
        (5, 'Pedro', 1.85)
    ]
    
    try:
        with sqlite3.connect(NOME_BANCO) as db:
            cursor = db.cursor()
            cursor.executemany('''
                INSERT INTO pessoas (id, nome, altura) 
                VALUES (?, ?, ?)
            ''', cad_pessoas)
        return True
    except sqlite3.Error as erro:
        print(f"Falha no cadastro em massa: {erro}")
        return False
    
def cadastrar_pessoa():
    print("\n ==== NOVO CADASTRO DE PESSOA ====")
    val_nome = input("Nome: ").strip()
    
    if not val_nome:
        print("Nome não pode ser vazio!")
        return False
    
    val_altura = input("Altura: ").strip()
    
    if not val_altura:
        print("Altura não pode ser vazio!")
        return False
    
    

    try:
        altura = float(val_altura) 
        
        if altura <= .3 or altura >= 3:
            print("Valor incoerente para altura!")
            return False
    except ValueError:
        print("Altura inválida! Deve ser um número.")
        return False
    
    try:
        
        with sqlite3.connect(NOME_BANCO) as db:
            cursor = db.cursor()
            cursor.execute('''
                INSERT INTO pessoas (nome, altura) 
                VALUES (?, ?)
            ''', (val_nome, altura))
            print(f"Cadastro de {val_nome} realizado com sucesso!")
            return True
    except sqlite3.Error as erro:
        print(f"Falha no cadastro da pessoa: {erro}")
        return False
    


def listar_pessoas():
    try:
        with sqlite3.connect(NOME_BANCO) as db:
            cursor = db.cursor()
            cursor.execute('SELECT id, nome, altura FROM pessoas order by nome')
            primeiro = cursor.fetchone()
            
            if not primeiro:
                print(f"[AVISO] Nenhuma pessoa cadastrada!")
                return True
        
            print(f"\n"+ "=" * 45)
            print(f"{'ID':<5} {'NOME':<28} {'ALTURA':>8}")
            print(f'-' * 45)
            
            id, nome, altura = primeiro
            print(f"{id:<5} {nome:<28} {altura:>8}m")
            
            for id, nome, altura in cursor:
                print(f"{id:<5} {nome:<28} {altura:>8}m")
            
            return True
            
    except sqlite3.Error as erro:
        print(f"Falha ao listar pessoas: {erro}")
        return False
    
def atualizar_pessoa():
    ...

def excluir_pessoa():
    ...
    
def buscar_pessoa_por_nome():
    print("\n --- BUSCA DE PESSOA POR NOME ---")
    
    termo = input("Digite o nome (ou parte dele) para busca: ").strip()
    
    if not termo:
        print("Termo de busca não pode ser vazio!")
        return False
    
    try:
        with sqlite3.connect(NOME_BANCO) as db:
            cursor = db.cursor()
            cursor.execute('''
                SELECT id, nome, altura FROM pessoas 
                WHERE nome LIKE ? ORDER BY nome
            ''', (f'%{termo}%',))
            
            primeiro = cursor.fetchone()
            
            if not primeiro:
                print(f"[AVISO] Nenhuma pessoa encontrada com o termo '{termo}'!")
                return True
            
            print(f"\n"+ "=" * 45)
            print(f"{'ID':<5} {'NOME':<28} {'ALTURA':>8}")
            print(f'-' * 45)
            
            id, nome, altura = primeiro
            print(f"{id:<5} {nome:<28} {altura:>8}m")
            
            for id, nome, altura in cursor:
                print(f"{id:<5} {nome:<28} {altura:>8}m")
            
            return True
    except sqlite3.Error as erro:
        print(f"Falha na busca de pessoas: {erro}")
        return False