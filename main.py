print("- SISTEMA CADASTRO CLIENTES -")
clientes = []

while True:
    print("\n--- MENU ---")
    print("1 - Cadastrar Cliente")
    print("2 - Mostrar Pessoas cadastradas")
    print("3 - Sair")
    
    opcao = input("Escolha uma das opções acima: ")
    
    if opcao == "1":
        print("Cadastrando cliente..")
        nome = input("Nome Completo: ")
        email = input("E-mail valido: ")
        numTele = input("Número de Telefone: ")
        clientes.append({"nome": nome, "email": email, "telefone": numTele})
    
    elif opcao == "2":
        if len(clientes) == 0:
            print("Nenhum cliente cadastrado.")
        else:
            for cliente in clientes:
                print(f"Nome: {cliente['nome']}")
                print(f"E-mail: {cliente['email']}")
                print(f"Telefone: {cliente['telefone']}")
                print("-" * 20)
    
    elif opcao == "3":
        print("Saindo do programa...")
        break
    
    else:
        print("Opção inválida, tente novamente.")
