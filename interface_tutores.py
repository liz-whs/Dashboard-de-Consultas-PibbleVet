import tkinter as tk
from tkinter import ttk, messagebox

from tutores import (
    carregar_tutores,
    salvar_tutores,
    gerar_id
)


def menu_tutor():

    janela = tk.Toplevel()
    janela.title("Gerenciamento de Tutores")
    janela.geometry("1000x650")
    janela.configure(bg="#160029")

    def limpar_campos():
        for campo in campos.values():
            campo.delete(0, tk.END)

    def atualizar_tabela():

        for item in tabela.get_children():
            tabela.delete(item)

        tutores = carregar_tutores()

        for tutor in tutores:

            tabela.insert(
                "",
                tk.END,
                values=(
                    tutor["id"],
                    tutor["nome"],
                    tutor["cpf"],
                    tutor["telefone"],
                    tutor["email"]
                )
            )

    def cadastrar():

        tutores = carregar_tutores()

        tutor = {
            "id": gerar_id(tutores),
            "nome": campos["Nome"].get(),
            "cpf": campos["CPF"].get(),
            "telefone": campos["Telefone"].get(),
            "email": campos["Email"].get(),
            "endereco": campos["Endereço"].get(),
            "animais": [
                animal.strip()
                for animal in campos["Animais"].get().split(",")
                if animal.strip()
            ]
        }

        tutores.append(tutor)

        salvar_tutores(tutores)

        atualizar_tabela()
        limpar_campos()

        messagebox.showinfo(
            "Sucesso",
            "Tutor cadastrado com sucesso!"
        )

    def buscar():

        nome = entry_busca.get().lower()

        for item in tabela.get_children():
            tabela.delete(item)

        tutores = carregar_tutores()

        for tutor in tutores:

            if nome in tutor["nome"].lower():

                tabela.insert(
                    "",
                    tk.END,
                    values=(
                        tutor["id"],
                        tutor["nome"],
                        tutor["cpf"],
                        tutor["telefone"],
                        tutor["email"]
                    )
                )

    def selecionar_tutor(event):

        item = tabela.focus()

        if not item:
            return

        id_tutor = tabela.item(item)["values"][0]

        tutores = carregar_tutores()

        for tutor in tutores:

            if tutor["id"] == id_tutor:

                limpar_campos()

                campos["Nome"].insert(0, tutor["nome"])
                campos["CPF"].insert(0, tutor["cpf"])
                campos["Telefone"].insert(0, tutor["telefone"])
                campos["Email"].insert(0, tutor["email"])
                campos["Endereço"].insert(0, tutor["endereco"])

                campos["Animais"].insert(
                    0,
                    ", ".join(tutor["animais"])
                )

                break

    def editar():

        item = tabela.focus()

        if not item:
            messagebox.showwarning(
                "Aviso",
                "Selecione um tutor."
            )
            return

        id_tutor = tabela.item(item)["values"][0]

        tutores = carregar_tutores()

        for tutor in tutores:

            if tutor["id"] == id_tutor:

                tutor["nome"] = campos["Nome"].get()
                tutor["cpf"] = campos["CPF"].get()
                tutor["telefone"] = campos["Telefone"].get()
                tutor["email"] = campos["Email"].get()
                tutor["endereco"] = campos["Endereço"].get()

                tutor["animais"] = [
                    animal.strip()
                    for animal in campos["Animais"].get().split(",")
                    if animal.strip()
                ]

                break

        salvar_tutores(tutores)

        atualizar_tabela()

        messagebox.showinfo(
            "Sucesso",
            "Tutor atualizado!"
        )

    def excluir():

        item = tabela.focus()

        if not item:
            messagebox.showwarning(
                "Aviso",
                "Selecione um tutor."
            )
            return

        resposta = messagebox.askyesno(
            "Confirmar",
            "Deseja excluir este tutor?"
        )

        if not resposta:
            return

        id_tutor = tabela.item(item)["values"][0]

        tutores = carregar_tutores()

        tutores = [
            tutor
            for tutor in tutores
            if tutor["id"] != id_tutor
        ]

        salvar_tutores(tutores)

        atualizar_tabela()

        limpar_campos()

        messagebox.showinfo(
            "Sucesso",
            "Tutor excluído!"
        )

    tk.Label(
        janela,
        text="Gerenciamento de Tutores",
        font=("Georgia", 28, "bold"),
        bg="#160029",
        fg="#F5E9E2",
    ).pack(pady=10)

    frame_form = tk.Frame(
        janela,
        bg="#160029"
    )

    frame_form.pack(pady=10)

    campos = {}

    labels = [
        "Nome",
        "CPF",
        "Telefone",
        "Email",
        "Endereço",
        "Animais"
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
        text="Buscar Tutor:",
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
            "CPF",
            "Telefone",
            "Email"
        ),
        show="headings"
    )

    colunas = [
        "ID",
        "Nome",
        "CPF",
        "Telefone",
        "Email"
    ]

    for coluna in colunas:
        tabela.heading(coluna, text=coluna)
        tabela.column(coluna, width=150)

    tabela.pack(
        fill="both",
        expand=True
    )

    tabela.bind(
        "<<TreeviewSelect>>",
        selecionar_tutor
    )

    atualizar_tabela()