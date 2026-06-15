import pickle

ARQUIVO = "dados_veterinarios.pkl"

def carregar_veterinarios():
    try:
        with open(ARQUIVO, "rb") as arquivo:
            return pickle.load(arquivo)
    except FileNotFoundError:
        return []

def salvar_veterinarios(veterinarios):
    with open(ARQUIVO, "wb") as arquivo:
        pickle.dump(veterinarios, arquivo)

def gerar_id(veterinarios):
    if len(veterinarios) == 0:
        return 1
    else:
        return veterinarios[-1]["id"] + 1

def cadastrar_veterinario(veterinarios):
    print("\n--- Cadastrar Veterinário ---")
    nome = input("Nome do veterinário: ")
    crmv = input("CRMV: ")
    especialidade = input("Especialidade: ")
    telefone = input("Telefone: ")
    horarios = []
    print("Insira os horários disponíveis (deixe em branco e pressione ENTER para parar):")
    while True:
        hora = input("- Horário: ")
        if hora == "":
            break
        horarios.append(hora)

    veterinario = {
        "id": gerar_id(veterinarios),
        "nome": nome,
        "crmv": crmv,
        "especialidade": especialidade,
        "telefone": telefone,
        "horarios": horarios
    }
    veterinarios.append(veterinario)
    salvar_veterinarios(veterinarios)
    print(f"Veterinário cadastrado com sucesso! ID gerado: {veterinario['id']}")

def listar_veterinarios(veterinarios):
    if len(veterinarios) == 0:
        print("\nNenhum veterinário cadastrado.")
        return
        
    print("\n--- Lista de Veterinários ---")
    for vet in veterinarios:
        print(f"""
ID: {vet['id']}
Nome: {vet['nome']}
CRMV: {vet['crmv']}
Especialidade: {vet['especialidade']}
Telefone: {vet['telefone']}
Horários: {', '.join(vet['horarios']) if vet['horarios'] else 'Nenhum horário cadastrado'}
-------------------------""")

def buscar_veterinario(veterinarios):
    print("\n--- Buscar Veterinário ---")
    id_vet = int(input("Digite o ID do veterinário: "))
    
    for vet in veterinarios:
        if vet["id"] == id_vet:
            print(f"""
Veterinário Encontrado:
ID: {vet['id']}
Nome: {vet['nome']}
CRMV: {vet['crmv']}
Especialidade: {vet['especialidade']}
Telefone: {vet['telefone']}
Horários: {', '.join(vet['horarios'])}
""")
            return vet
            
    print("Veterinário não encontrado.")
    return None

def editar_veterinario(veterinarios):
    print("\n--- Editar Veterinário ---")
    id_vet = int(input("Digite o ID do veterinário que deseja editar: "))
    
    for vet in veterinarios:
        if vet["id"] == id_vet:
            while True:
                print(f"""
Campos disponíveis para edição:
1 - Nome ({vet['nome']})
2 - CRMV ({vet['crmv']})
3 - Especialidade ({vet['especialidade']})
4 - Telefone ({vet['telefone']})
5 - Redefinir Horários ({', '.join(vet['horarios'])})
0 - Finalizar edição
""")
                opcao = input("Escolha o número do campo que deseja editar: ")
                if opcao == "1":
                    vet["nome"] = input("Novo nome: ")
                elif opcao == "2":
                    vet["crmv"] = input("Novo CRMV: ")
                elif opcao == "3":
                    vet["especialidade"] = input("Nova especialidade: ")
                elif opcao == "4":
                    vet["telefone"] = input("Novo telefone: ")
                elif opcao == "5":
                    horarios = []
                    print("Insira os novos horários (deixe em branco para parar):")
                    while True:
                        hora = input("- Horário: ")
                        if hora == "":
                            break
                        horarios.append(hora)
                    vet["horarios"] = horarios
                elif opcao == "0":
                    break
                else:
                    print("Opção inválida.")
            salvar_veterinarios(veterinarios)
            print("Cadastro atualizado com sucesso!")
            return
            
    print("Veterinário não encontrado.")

def excluir_veterinario(veterinarios):
    print("\n--- Excluir Veterinário ---")
    id_vet = int(input("Digite o ID do veterinário que deseja excluir: "))
    
    for vet in veterinarios:
        if vet["id"] == id_vet:
            veterinarios.remove(vet)
            salvar_veterinarios(veterinarios)
            print("Veterinário removido com sucesso!")
            return
            
    print("Veterinário não encontrado.")

def menu_veterinarios():
    veterinarios = carregar_veterinarios()
    while True:
        print("""
=== MENU VETERINÁRIOS ===
1 - Cadastrar veterinário
2 - Listar veterinários
3 - Buscar veterinário
4 - Editar veterinário
5 - Excluir veterinário
0 - Sair
""")
        opcao = input("Escolha uma opção: ")
        if opcao == '1':
            cadastrar_veterinario(veterinarios)
        elif opcao == '2':
            listar_veterinarios(veterinarios)
        elif opcao == '3':
            buscar_veterinario(veterinarios)
        elif opcao == '4':
            editar_veterinario(veterinarios)
        elif opcao == '5':
            excluir_veterinario(veterinarios)
        elif opcao == '0':
            print("Sistema encerrado.")
        else:
            print("Opção inválida.")

if __name__ == "__main__":
    menu_veterinarios()