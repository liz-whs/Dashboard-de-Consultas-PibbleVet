import tkinter as tk
from tkinter import ttk, messagebox

from animais import (
    carregar_animais,
    salvar_animais,
    gerar_id
)

def menu_animais():

    janela = tk.Toplevel()
    janela.title("Gerenciamento de Animais")
    janela.geometry("1000x650")
    janela.configure(bg="#160029")

    def limpar_campos():
        for campo in campos.values():
            campo.delete(0, tk.END)

    def atualizar_tabela():

        for item in tabela.get_children():
            tabela.delete(item)

        animais = carregar_animais()

        for animal in animais:

            tabela.insert(
                "",
                tk.END,
                values=(
                    animal["id_animal"],
                    animal["nome"],
                    animal["especie"],
                    animal["raca"],
                    animal["idade"],
                    animal["peso"],
                    animal["sexo"],
                    animal["id_tutor"]
                )
            )

    def cadastrar():

        try:

            animais = carregar_animais()

            novo_animal = {
                "id_animal": gerar_id(animais),
                "nome": campos["Nome"].get(),
                "especie": campos["Espécie"].get(),
                "raca": campos["Raça"].get(),
                "idade": campos["Idade"].get(),
                "peso": campos["Peso"].get(),
                "sexo": campos["Sexo"].get(),
                "id_tutor": int(campos["ID Tutor"].get())
            }

            animais.append(novo_animal)

            salvar_animais(animais)

            atualizar_tabela()
            limpar_campos()

            messagebox.showinfo(
                "Sucesso",
                "Animal cadastrado com sucesso!"
            )

        except ValueError:
            messagebox.showerror(
                "Erro",
                "ID do Tutor deve ser numérico."
            )

    def buscar():

        nome = entry_busca.get().lower()

        for item in tabela.get_children():
            tabela.delete(item)

        animais = carregar_animais()

        for animal in animais:

            if nome in animal["nome"].lower():

                tabela.insert(
                    "",
                    tk.END,
                    values=(
                        animal["id_animal"],
                        animal["nome"],
                        animal["especie"],
                        animal["raca"],
                        animal["idade"],
                        animal["peso"],
                        animal["sexo"],
                        animal["id_tutor"]
                    )
                )

    def selecionar_animal(event):

        item = tabela.focus()

        if not item:
            return

        valores = tabela.item(item)["values"]

        limpar_campos()

        campos["Nome"].insert(0, valores[1])
        campos["Espécie"].insert(0, valores[2])
        campos["Raça"].insert(0, valores[3])
        campos["Idade"].insert(0, valores[4])
        campos["Peso"].insert(0, valores[5])
        campos["Sexo"].insert(0, valores[6])
        campos["ID Tutor"].insert(0, valores[7])

    def editar():
        item = tabela.focus()
        if not item:
            messagebox.showwarning(
                "Aviso",
                "Selecione um animal."
            )
            return
        id_animal = tabela.item(item)["values"][0]
        animais = carregar_animais()
        for animal in animais:
            if animal["id_animal"] == id_animal:
                animal["nome"] = campos["Nome"].get()
                animal["especie"] = campos["Espécie"].get()
                animal["raca"] = campos["Raça"].get()
                animal["idade"] = campos["Idade"].get()
                animal["peso"] = campos["Peso"].get()
                animal["sexo"] = campos["Sexo"].get()
                animal["id_tutor"] = int(campos["ID Tutor"].get())
                break
        salvar_animais(animais)
        atualizar_tabela()
        messagebox.showinfo(
            "Sucesso",
            "Animal atualizado!"
        )

    def excluir():
        item = tabela.focus()
        if not item:
            messagebox.showwarning(
                "Aviso",
                "Selecione um animal."
            )
            return
        resposta = messagebox.askyesno(
            "Confirmar",
            "Deseja excluir este animal?"
        )
        if not resposta:
            return
        id_animal = tabela.item(item)["values"][0]
        animais = carregar_animais()
        animais = [
            animal
            for animal in animais
            if animal["id_animal"] != id_animal
        ]
        salvar_animais(animais)
        atualizar_tabela()
        limpar_campos()
        messagebox.showinfo(
            "Sucesso",
            "Animal excluído!"
        )

    tk.Label(
        janela,
        text="Gerenciamento de Animais",
        font=("Georgia", 22, "bold"),
        bg="#160029",
        fg="white"
    ).pack(pady=10)

    frame_form = tk.Frame(
        janela,
        bg="#160029"
    )

    frame_form.pack(pady=10)

    campos = {}

    labels = [
        "Nome",
        "Espécie",
        "Raça",
        "Idade",
        "Peso",
        "Sexo",
        "ID Tutor"
    ]

    for i, texto in enumerate(labels):

        tk.Label(
            frame_form,
            text=texto,
            bg="#160029",
            fg="white"
        ).grid(
            row=i,
            column=0,
            padx=5,
            pady=5,
            sticky="w"
        )

        entrada = tk.Entry(
            frame_form,
            width=35
        )

        entrada.grid(
            row=i,
            column=1,
            padx=5,
            pady=5
        )

        campos[texto] = entrada

    frame_busca = tk.Frame(
        janela,
        bg="#160029"
    )

    frame_busca.pack(pady=10)

    tk.Label(
        frame_busca,
        text="Buscar Animal:",
        bg="#160029",
        fg="white"
    ).pack(side="left")

    entry_busca = tk.Entry(
        frame_busca,
        width=30
    )

    entry_busca.pack(
        side="left",
        padx=5
    )

    tk.Button(
        frame_busca,
        text="Buscar",
        command=buscar,
        bg="#D44D5C",
        fg="white"
    ).pack(side="left")

    frame_botoes = tk.Frame(
        janela,
        bg="#160029"
    )

    frame_botoes.pack(pady=10)

    tk.Button(
        frame_botoes,
        text="Cadastrar",
        command=cadastrar,
        width=12,
        bg="#773344",
        fg="#F5E9E2",
        activebackground="#D44D5C",
        activeforeground="#F5E9E2"
    ).pack(side="left", padx=5)

    tk.Button(
        frame_botoes,
        text="Editar",
        command=editar,
        width=12,
        bg="#773344",
        fg="#F5E9E2",
        activebackground="#D44D5C",
        activeforeground="#F5E9E2"
    ).pack(side="left", padx=5)

    tk.Button(
        frame_botoes,
        text="Excluir",
        command=excluir,
        width=12,
        bg="#773344",
        fg="#F5E9E2",
        activebackground="#D44D5C",
        activeforeground="#F5E9E2"
    ).pack(side="left", padx=5)

    tk.Button(
        frame_botoes,
        text="Atualizar",
        command=atualizar_tabela,
        width=12,
        bg="#773344",
        fg="#F5E9E2",
        activebackground="#D44D5C",
        activeforeground="#F5E9E2"
    ).pack(side="left", padx=5)

    frame_tabela = tk.Frame(janela)

    frame_tabela.pack(
        fill="both",
        expand=True,
        padx=10,
        pady=10
    )

    tabela = ttk.Treeview(
        frame_tabela,
        columns=(
            "ID",
            "Nome",
            "Espécie",
            "Raça",
            "Idade",
            "Peso",
            "Sexo",
            "Tutor"
        ),
        show="headings"
    )

    colunas = [
        "ID",
        "Nome",
        "Espécie",
        "Raça",
        "Idade",
        "Peso",
        "Sexo",
        "Tutor"
    ]

    for coluna in colunas:
        tabela.heading(coluna, text=coluna)
        tabela.column(coluna, width=100)

    tabela.pack(
        fill="both",
        expand=True
    )

    tabela.bind(
        "<<TreeviewSelect>>",
        selecionar_animal
    )

    atualizar_tabela()