import pickle

ARQUIVO = "dados_tutores.pkl"
ARQUIVO_ANIMAIS = "dados_animais.pkl"

def carregar_tutores():
    try:
        with open(ARQUIVO, "rb") as arquivo:
            return pickle.load(arquivo)
    except FileNotFoundError:
        return []

def salvar_tutores(tutores):
    with open(ARQUIVO, "wb") as arquivo:
        pickle.dump(tutores, arquivo)

def gerar_id(tutores):
    if len(tutores) == 0:
        return 1
    else:
        return tutores[-1]["id"] + 1

def cadastrar_tutor(tutores):
    nome = input("Insira o nome do tutor: ")
    cpf = input("Insira o CPF do tutor: ")
    telefone = input("Insira o telefone do tutor: ")
    email = input("Insira o e-mail do tutor: ")
    endereco = input("Insira o endereço do tutor: ")
    id_tutor = gerar_id(tutores)

    animais = []
    qtd = int(input("Quantos animais deseja vincular? "))

    for i in range(qtd):
        nome_animal = input("Insira o nome do animal: ")
        animais.append(nome_animal)

    tutor = {
        "id": id_tutor,
        "nome": nome,
        "cpf": cpf,
        "telefone": telefone,
        "email": email,
        "endereco": endereco,
        "animais": animais
    }
    tutores.append(tutor)
    salvar_tutores(tutores)
    print("Cliente cadastrado com sucesso!")
    print("ID do cliente:", id_tutor)

def listar_tutor(tutores):
    if len(tutores) == 0:
        print("Nenhum tutor encontrado.")
    else:
        for tutor in tutores:
            print("\n----------------")
            print("ID:", tutor["id"])
            print("Nome:", tutor["nome"])
            print("CPF:", tutor["cpf"])
            print("Telefone:", tutor["telefone"])
            print("E-mail:", tutor["email"])
            print("Endereço:", tutor["endereco"])

            print("Animais:")
            for animal in tutor["animais"]:
                print(f"  • {animal}")

def buscar_tutor(tutores):
    id_tutor = int(input("Insira o ID: "))
    for tutor in tutores:
        if tutor["id"] == id_tutor:
            print("      TUTOR ENCONTRADO")
            print("="*35)
            print(f"ID: {tutor['id']}")
            print(f"Nome: {tutor['nome']}")
            print(f"CPF: {tutor['cpf']}")
            print(f"Telefone: {tutor['telefone']}")
            print(f"E-mail: {tutor['email']}")
            print(f"Endereço: {tutor['endereco']}")
            print("\nAnimais:")
            for animal in tutor["animais"]:
                print(f"• {animal}")
            print("="*35)
            return
    print("Tutor não encontrado.")

def editar_tutor(tutores):
    id = int(input("insira o ID: "))
    for tutor in tutores:
        if tutor["id"] == id:
            while True:
                print(f"""
Campos disponíveis para edição:
1 - Nome ({tutor['nome']})
2 - CPF ({tutor['cpf']})
3 - Telefone ({tutor['telefone']})
4 - E-mail ({tutor['email']})
5 - Endereço ({tutor['endereco']})
6 - Redefinir lista de nomes de animais ({tutor['animais']})
0 - Finalizar edição
""")
                opcao = input("Escolha o número do campo que deseja editar: ")
                if opcao == "1":
                    tutor["nome"] = input("Novo nome: ")
                elif opcao == "2":
                    tutor["cpf"] = input("Novo CPF: ")
                elif opcao == "3":
                    tutor["telefone"] = input("Novo telefone: ")
                elif opcao == "4":
                    tutor["email"] = input("Novo e-mail: ")
                elif opcao == "5":
                    tutor["endereco"] = input("Novo endereço: ")
                elif opcao == "6":
                    animais = []
                    qtd = int(input("Quantos animais deseja vincular? "))
                    for i in range(qtd):
                        nome_animal = input("Insira o nome do animal: ")
                        animais.append(nome_animal)
                    tutor["animais"] = animais
                elif opcao == "0":
                    break
                else:
                    print("Opção inválida.")
            salvar_tutores(tutores)
            print("Tutor atualizado!")
            return
    print("Tutor não encontrado.")

def excluir_tutor(tutores):
    id = int(input("Insira o ID: "))
    for tutor in tutores:
        if tutor["id"] == id:
            tutores.remove(tutor)
            salvar_tutores(tutores)
            try:
                with open(ARQUIVO_ANIMAIS, "rb") as arquivo:
                    animais = pickle.load(arquivo)
                animais_filtrados = [animal for animal in animais if animal.get("id_tutor") != id]
                with open(ARQUIVO_ANIMAIS, "wb") as arquivo:
                    pickle.dump(animais_filtrados, arquivo)
            except FileNotFoundError:
                pass
                
            print("Tutor e seus respectivos animais removidos com sucesso!")
            return
    else:
        print("Tutor não encontrado.")

def menu_tutor():
    tutores = carregar_tutores()
    while True:
        print("""
=== MENU TUTORES ===
1 - Cadastrar tutor
2 - Listar tutores
3 - Buscar tutor
4 - Editar tutor
5 - Excluir tutor
0 - Sair
""")
        opcao = input("Escolha: ")
        if opcao == "1":
            cadastrar_tutor(tutores)
        elif opcao == "2":
            listar_tutor(tutores)
        elif opcao == "3":
            buscar_tutor(tutores)
        elif opcao == "4":
            editar_tutor(tutores)
        elif opcao == "5":
            excluir_tutor(tutores)
        elif opcao == "0":
            print("Sistema encerrado.")
            break
        else:
            print("Opção inválida.")
if __name__ == "__main__":
    menu_tutor()