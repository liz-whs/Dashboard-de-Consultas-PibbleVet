import pickle
from animais import carregar_animais

ARQUIVO = "dados_prontuarios.pkl"

animal_selecionado = None

def carregar_prontuarios():
    try:
        with open(ARQUIVO, "rb") as arquivo:
            return pickle.load(arquivo)
    except FileNotFoundError:
        return []

def salvar_prontuarios(prontuarios):
    with open(ARQUIVO, "wb") as arquivo:
        pickle.dump(prontuarios, arquivo)

prontuarios = carregar_prontuarios()

def listar_animais():
    animais = carregar_animais()
    if len(animais) == 0:
        print("Nenhum animal cadastrado.")
        return
    print("\n=== ANIMAIS ===")
    for a in animais:
        print(f"{a['id_animal']} - {a['nome']}")


def escolher_animal():
    animais = carregar_animais()
    listar_animais()
    if len(animais) == 0:
        return None
    try:
        id_escolhido = int(input("ID do animal: "))
    except ValueError:
        print("ID inválido.")
        return None
    for a in animais:
        if a["id_animal"] == id_escolhido:
            return a
    print("Animal não encontrado.")
    return None


def buscar_prontuarios(id_animal):
    lista = []

    for p in prontuarios:
        if p["id_animal"] == id_animal:
            lista.append(p)

    return lista


def escolher_prontuario(id_animal):
    lista = buscar_prontuarios(id_animal)

    if not lista:
        print("Nenhum prontuário encontrado.")
        return None

    print("\n=== PRONTUÁRIOS ===")

    for i, p in enumerate(lista, start=1):
        print(
            f"{i} - Exame: {p['exame']} | Medicamento: {p['medicamento']}"
        )

    try:
        escolha = int(input("Escolha o número do prontuário: "))

        if 1 <= escolha <= len(lista):
            return lista[escolha - 1]

        print("Opção inválida.")
        return None

    except ValueError:
        print("Digite um número válido.")
        return None


def criar_prontuario(animal):
    exame = input("Exame? (s/n): ").lower()

    if exame == "s":
        tipo_exame = input("Qual exame: ")
    else:
        tipo_exame = "Não solicitado"

    medicamento = input("Medicamento? (s/n): ").lower()

    if medicamento == "s":
        nome_medicamento = input("Qual medicamento: ")
    else:
        nome_medicamento = "Não prescrito"

    prontuario = {
        "id_animal": animal["id_animal"],
        "nome_animal": animal["nome"],
        "exame": tipo_exame,
        "medicamento": nome_medicamento,
        "observacao": input("Observação: ")
    }

    prontuarios.append(prontuario)
    salvar_prontuarios(prontuarios)

    print("Prontuário criado com sucesso!")


def consultar_prontuario(p):
    print("\n=== PRONTUÁRIO ===")
    print("Animal:", p["nome_animal"])
    print("Exame:", p["exame"])
    print("Medicamento:", p["medicamento"])
    print("Observação:", p["observacao"])


def editar_prontuario(p):
    if input("Alterar exame? (s/n): ").lower() == "s":
        p["exame"] = input("Novo exame: ")
    if input("Alterar medicamento? (s/n): ").lower() == "s":
        p["medicamento"] = input("Novo medicamento: ")
    if input("Alterar observação? (s/n): ").lower() == "s":
        p["observacao"] = input("Nova observação: ")
    salvar_prontuarios(prontuarios)
    print("Prontuário atualizado!")


def excluir_prontuario(p):
    prontuarios.remove(p)
    salvar_prontuarios(prontuarios)

    print("Prontuário excluído com sucesso!")


def menu_prontuario():
    global animal_selecionado
    while True:
        print("""
=== MENU PRONTUÁRIOS ===

1 - Selecionar animal
2 - Consultar prontuários
3 - Criar prontuário
4 - Editar prontuário
5 - Excluir prontuário
0 - Sair
""")
        opcao = input("Escolha: ")
        if opcao == "1":
            animal_selecionado = escolher_animal()
            if animal_selecionado:
                print(
                    f"Animal selecionado: {animal_selecionado['nome']}"
                )
        elif opcao == "2":
            if not animal_selecionado:
                print("Selecione um animal primeiro.")
                continue
            lista = buscar_prontuarios(
                animal_selecionado["id_animal"]
            )
            if not lista:
                print("Não existe prontuário.")
                continue
            for i, p in enumerate(lista, start=1):
                print(f"\n--- Prontuário {i} ---")
                consultar_prontuario(p)
        elif opcao == "3":
            if not animal_selecionado:
                print("Selecione um animal primeiro.")
                continue
            criar_prontuario(animal_selecionado)
        elif opcao == "4":
            if not animal_selecionado:
                print("Selecione um animal primeiro.")
                continue
            p = escolher_prontuario(
                animal_selecionado["id_animal"]
            )
            if p:
                editar_prontuario(p)
        elif opcao == "5":
            if not animal_selecionado:
                print("Selecione um animal primeiro.")
                continue
            p = escolher_prontuario(
                animal_selecionado["id_animal"]
            )
            if p:
                excluir_prontuario(p)
        elif opcao == "0":
            print("Sistema encerrado.")
            break
        else:
            print("Opção inválida.")

if __name__ == "__main__":
    menu_prontuario()