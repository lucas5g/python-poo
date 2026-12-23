from crud import atualizar_pessoa, cadastrar_pessoa, cadastro_em_massa, criar_banco, excluir_pessoa, listar_pessoas, buscar_pessoa_por_nome

def exibir_menu():
    print("\n" + "=" * 30)
    print("  SISTEMA DE CADASTRO")
    print("=" * 30)
    print("1 - Cadastrar pessoa")
    print("2 - Listar pessoas")
    print("3 - Atualizar pessoa")
    print("4 - Excluir pessoa")
    print("5 - Buscar por nome")
    print("0 - Sair")
    print("=" * 30)
    

if not criar_banco():
    print("Algum problema aconteceu ao criar o banco")
    raise SystemExit
    
# cadastro_em_massa()  # Preenche o banco com dados iniciais
while True:
    exibir_menu()
    opcao = input("Escolha uma opção: ").strip()
    
    match opcao:
        case "1":
            if not cadastrar_pessoa():
                print("Não foi possível cadastrar a pessoa!") 
        case "2":
            if not listar_pessoas():
                print("Não foi possível listar as pessoas!")
        case "3":
            if not atualizar_pessoa():
                print("Não foi possível atualizar a pessoa!")
        case "4":
            if not excluir_pessoa():
                print("Não foi possível excluir a pessoa!")
        case "5":
            if not buscar_pessoa_por_nome():
                print("Não foi possível buscar a pessoa!")
        case "0":
            print("Encerrando o sistema...")
            break
        
        case _:
            print("Opção inválida! Escolha um valor entre 0 e 5!")
            
    input("\nPressione Enter para continuar...")