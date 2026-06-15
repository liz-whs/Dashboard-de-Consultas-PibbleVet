import tkinter as tk
from tkinter import ttk, messagebox

from veterinarios import (
    carregar_veterinarios,
    salvar_veterinarios,
    gerar_id
)

def menu_veterinarios():

    janela = tk.Toplevel()
    janela.title("Gerenciamento de Veterinários")
    janela.geometry("1000x650")
    janela.configure(bg="#160029")

    def limpar_campos():
        for campo in campos.values():
            campo.delete(0, tk.END)

    def atualizar_tabela():

        for item in tabela.get_children():
            tabela.delete(item)

        veterinarios = carregar_veterinarios()

        for vet in veterinarios:

            tabela.insert(
                "",
                tk.END,
                values=(
                    vet["id"],
                    vet["nome"],
                    vet["crmv"],
                    vet["especialidade"],
                    vet["telefone"],
                    ", ".join(vet["horarios"])
                )
            )

    def cadastrar():

        veterinarios = carregar_veterinarios()

        horarios = [
            h.strip()
            for h in campos["Horários"].get().split(",")
            if h.strip()
        ]

        novo_vet = {
            "id": gerar_id(veterinarios),
            "nome": campos["Nome"].get(),
            "crmv": campos["CRMV"].get(),
            "especialidade": campos["Especialidade"].get(),
            "telefone": campos["Telefone"].get(),
            "horarios": horarios
        }

        veterinarios.append(novo_vet)

        salvar_veterinarios(veterinarios)

        atualizar_tabela()
        limpar_campos()

        messagebox.showinfo(
            "Sucesso",
            "Veterinário cadastrado com sucesso!"
        )

    def buscar():

        nome = entry_busca.get().lower()

        for item in tabela.get_children():
            tabela.delete(item)

        veterinarios = carregar_veterinarios()

        for vet in veterinarios:

            if nome in vet["nome"].lower():

                tabela.insert(
                    "",
                    tk.END,
                    values=(
                        vet["id"],
                        vet["nome"],
                        vet["crmv"],
                        vet["especialidade"],
                        vet["telefone"],
                        ", ".join(vet["horarios"])
                    )
                )

    def selecionar_veterinario(event):

        item = tabela.focus()

        if not item:
            return

        valores = tabela.item(item)["values"]

        limpar_campos()

        campos["Nome"].insert(0, valores[1])
        campos["CRMV"].insert(0, valores[2])
        campos["Especialidade"].insert(0, valores[3])
        campos["Telefone"].insert(0, valores[4])
        campos["Horários"].insert(0, valores[5])

    def editar():

        item = tabela.focus()

        if not item:
            messagebox.showwarning(
                "Aviso",
                "Selecione um veterinário."
            )
            return

        id_vet = tabela.item(item)["values"][0]

        veterinarios = carregar_veterinarios()

        for vet in veterinarios:

            if vet["id"] == id_vet:

                vet["nome"] = campos["Nome"].get()
                vet["crmv"] = campos["CRMV"].get()
                vet["especialidade"] = campos["Especialidade"].get()
                vet["telefone"] = campos["Telefone"].get()

                vet["horarios"] = [
                    h.strip()
                    for h in campos["Horários"].get().split(",")
                    if h.strip()
                ]

                break

        salvar_veterinarios(veterinarios)

        atualizar_tabela()

        messagebox.showinfo(
            "Sucesso",
            "Veterinário atualizado!"
        )

    def excluir():

        item = tabela.focus()

        if not item:
            messagebox.showwarning(
                "Aviso",
                "Selecione um veterinário."
            )
            return

        resposta = messagebox.askyesno(
            "Confirmar",
            "Deseja excluir este veterinário?"
        )

        if not resposta:
            return

        id_vet = tabela.item(item)["values"][0]

        veterinarios = carregar_veterinarios()

        veterinarios = [
            vet
            for vet in veterinarios
            if vet["id"] != id_vet
        ]

        salvar_veterinarios(veterinarios)

        atualizar_tabela()
        limpar_campos()

        messagebox.showinfo(
            "Sucesso",
            "Veterinário excluído!"
        )

    tk.Label(
        janela,
        text="Gerenciamento de Veterinários",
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
        "CRMV",
        "Especialidade",
        "Telefone",
        "Horários"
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
        text="Buscar Veterinário:",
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
            "CRMV",
            "Especialidade",
            "Telefone",
            "Horários"
        ),
        show="headings"
    )

    colunas = [
        "ID",
        "Nome",
        "CRMV",
        "Especialidade",
        "Telefone",
        "Horários"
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
        selecionar_veterinario
    )

    atualizar_tabela()