import tkinter as tk
from tkinter import ttk, messagebox

from consultas import (
    carregar_consultas,
    salvar_consultas,
    gerar_id,
    buscar_nome_tutor,
    buscar_nome_animal,
    buscar_nome_veterinario
)

from tutores import carregar_tutores
from animais import carregar_animais
from veterinarios import carregar_veterinarios


def menu_consultas():

    janela = tk.Toplevel()
    janela.title("Gerenciamento de Consultas")
    janela.geometry("1100x650")
    janela.configure(bg="#160029")

    def atualizar_combobox():

        combo_tutor["values"] = [
            f"{t['id']} - {t['nome']}"
            for t in carregar_tutores()
        ]

        combo_animal["values"] = [
            f"{a['id_animal']} - {a['nome']}"
            for a in carregar_animais()
        ]

        combo_veterinario["values"] = [
            f"{v['id']} - {v['nome']}"
            for v in carregar_veterinarios()
        ]

    def limpar_campos():

        combo_tutor.set("")
        combo_animal.set("")
        combo_veterinario.set("")

        entry_data.delete(0, tk.END)
        entry_hora.delete(0, tk.END)
        entry_tipo.delete(0, tk.END)

    def atualizar_tabela():

        for item in tabela.get_children():
            tabela.delete(item)

        consultas = carregar_consultas()

        for consulta in consultas:

            tabela.insert(
                "",
                tk.END,
                values=(
                    consulta["id"],
                    buscar_nome_tutor(
                        consulta["id_tutor"]
                    ),
                    buscar_nome_animal(
                        consulta["id_animal"]
                    ),
                    buscar_nome_veterinario(
                        consulta["id_veterinario"]
                    ),
                    consulta["data"],
                    consulta["hora"],
                    consulta["tipo"],
                    consulta["status"]
                )
            )

    def cadastrar():

        try:

            consultas = carregar_consultas()

            consulta = {

                "id": gerar_id(consultas),

                "id_tutor": int(
                    combo_tutor.get().split(" - ")[0]
                ),

                "id_animal": int(
                    combo_animal.get().split(" - ")[0]
                ),

                "id_veterinario": int(
                    combo_veterinario.get().split(" - ")[0]
                ),

                "data": entry_data.get(),

                "hora": entry_hora.get(),

                "tipo": entry_tipo.get(),

                "status": "Agendada"
            }

            consultas.append(consulta)

            salvar_consultas(consultas)

            atualizar_tabela()

            limpar_campos()

            messagebox.showinfo(
                "Sucesso",
                "Consulta cadastrada!"
            )

        except Exception as erro:

            messagebox.showerror(
                "Erro",
                f"Erro ao cadastrar:\n{erro}"
            )

    def selecionar_consulta(event):

        item = tabela.focus()

        if not item:
            return

        valores = tabela.item(item)["values"]

        tutor_nome = valores[1]
        animal_nome = valores[2]
        vet_nome = valores[3]

        for tutor in carregar_tutores():
            if tutor["nome"] == tutor_nome:
                combo_tutor.set(
                    f"{tutor['id']} - {tutor['nome']}"
                )

        for animal in carregar_animais():
            if animal["nome"] == animal_nome:
                combo_animal.set(
                    f"{animal['id_animal']} - {animal['nome']}"
                )

        for vet in carregar_veterinarios():
            if vet["nome"] == vet_nome:
                combo_veterinario.set(
                    f"{vet['id']} - {vet['nome']}"
                )

        entry_data.delete(0, tk.END)
        entry_data.insert(0, valores[4])

        entry_hora.delete(0, tk.END)
        entry_hora.insert(0, valores[5])

        entry_tipo.delete(0, tk.END)
        entry_tipo.insert(0, valores[6])

    def editar():

        item = tabela.focus()

        if not item:
            messagebox.showwarning(
                "Aviso",
                "Selecione uma consulta."
            )
            return

        id_consulta = tabela.item(item)["values"][0]

        consultas = carregar_consultas()

        for consulta in consultas:

            if consulta["id"] == id_consulta:

                consulta["id_tutor"] = int(
                    combo_tutor.get().split(" - ")[0]
                )

                consulta["id_animal"] = int(
                    combo_animal.get().split(" - ")[0]
                )

                consulta["id_veterinario"] = int(
                    combo_veterinario.get().split(" - ")[0]
                )

                consulta["data"] = entry_data.get()
                consulta["hora"] = entry_hora.get()
                consulta["tipo"] = entry_tipo.get()

                break

        salvar_consultas(consultas)

        atualizar_tabela()

        messagebox.showinfo(
            "Sucesso",
            "Consulta atualizada!"
        )

    def excluir():

        item = tabela.focus()

        if not item:
            messagebox.showwarning(
                "Aviso",
                "Selecione uma consulta."
            )
            return

        resposta = messagebox.askyesno(
            "Confirmar",
            "Deseja excluir esta consulta?"
        )

        if not resposta:
            return

        id_consulta = tabela.item(item)["values"][0]

        consultas = carregar_consultas()

        consultas = [
            consulta
            for consulta in consultas
            if consulta["id"] != id_consulta
        ]

        salvar_consultas(consultas)

        atualizar_tabela()

        limpar_campos()

        messagebox.showinfo(
            "Sucesso",
            "Consulta excluída!"
        )

    def buscar():

        texto = entry_busca.get().lower()

        for item in tabela.get_children():
            tabela.delete(item)

        consultas = carregar_consultas()

        for consulta in consultas:

            tutor = buscar_nome_tutor(
                consulta["id_tutor"]
            )

            animal = buscar_nome_animal(
                consulta["id_animal"]
            )

            if (
                texto in tutor.lower()
                or texto in animal.lower()
            ):

                tabela.insert(
                    "",
                    tk.END,
                    values=(
                        consulta["id"],
                        tutor,
                        animal,
                        buscar_nome_veterinario(
                            consulta["id_veterinario"]
                        ),
                        consulta["data"],
                        consulta["hora"],
                        consulta["tipo"],
                        consulta["status"]
                    )
                )

    tk.Label(
        janela,
        text="Gerenciamento de Consultas",
        font=("Georgia", 28, "bold"),
        bg="#160029",
        fg="#F5E9E2",
    ).pack(pady=10)

    frame_form = tk.Frame(
        janela,
        bg="#160029"
    )
    frame_form.pack(pady=10)

    tk.Label(frame_form, text="Tutor", bg="#160029", fg="white").grid(row=0, column=0, padx=5, pady=5)

    combo_tutor = ttk.Combobox(frame_form, width=35)
    combo_tutor.grid(row=0, column=1)

    tk.Label(frame_form, text="Animal", bg="#160029", fg="white").grid(row=1, column=0, padx=5, pady=5)

    combo_animal = ttk.Combobox(frame_form, width=35)
    combo_animal.grid(row=1, column=1)

    tk.Label(frame_form, text="Veterinário", bg="#160029", fg="white").grid(row=2, column=0, padx=5, pady=5)

    combo_veterinario = ttk.Combobox(frame_form, width=35)
    combo_veterinario.grid(row=2, column=1)

    tk.Label(frame_form, text="Data", bg="#160029", fg="white").grid(row=3, column=0, padx=5, pady=5)

    entry_data = tk.Entry(frame_form, width=38)
    entry_data.grid(row=3, column=1)

    tk.Label(frame_form, text="Hora", bg="#160029", fg="white").grid(row=4, column=0, padx=5, pady=5)

    entry_hora = tk.Entry(frame_form, width=38)
    entry_hora.grid(row=4, column=1)

    tk.Label(frame_form, text="Tipo", bg="#160029", fg="white").grid(row=5, column=0, padx=5, pady=5)

    entry_tipo = tk.Entry(frame_form, width=38)
    entry_tipo.grid(row=5, column=1)

    frame_busca = tk.Frame(janela, bg="#160029")
    frame_busca.pack(pady=10)

    tk.Label(frame_busca, text="Buscar:", bg="#160029", fg="white").pack(side="left")

    entry_busca = tk.Entry(frame_busca, width=30)
    entry_busca.pack(side="left", padx=5)

    tk.Button(
        frame_busca,
        text="Buscar",
        command=buscar,
        bg="#D44D5C",
        fg="white"
    ).pack(side="left")

    frame_botoes = tk.Frame(janela, bg="#160029")
    frame_botoes.pack(pady=10)

    tk.Button(frame_botoes, 
        text="Cadastrar", 
        bg="#773344",
        fg="#F5E9E2",
        activebackground="#D44D5C",
        activeforeground="#F5E9E2",
        width=12, 
        command=cadastrar).pack(side="left", padx=5)

    tk.Button(frame_botoes, 
        text="Editar", 
        bg="#773344",
        fg="#F5E9E2",
        activebackground="#D44D5C",
        activeforeground="#F5E9E2", 
        width=12, 
        command=editar).pack(side="left", padx=5)

    tk.Button(frame_botoes, 
        text="Excluir", 
        bg="#773344",
        fg="#F5E9E2",
        activebackground="#D44D5C",
        activeforeground="#F5E9E2",
        width=12, 
        command=excluir).pack(side="left", padx=5)

    tk.Button(frame_botoes, 
        text="Atualizar", 
        bg="#773344",
        fg="#F5E9E2",
        activebackground="#D44D5C",
        activeforeground="#F5E9E2",
        width=12, 
        command=atualizar_tabela).pack(side="left", padx=5)

    frame_tabela = tk.Frame(janela)
    frame_tabela.pack(fill="both", expand=True, padx=10, pady=10)

    tabela = ttk.Treeview(
        frame_tabela,
        columns=(
            "ID",
            "Tutor",
            "Animal",
            "Veterinário",
            "Data",
            "Hora",
            "Tipo",
            "Status"
        ),
        show="headings"
    )

    for coluna in (
        "ID",
        "Tutor",
        "Animal",
        "Veterinário",
        "Data",
        "Hora",
        "Tipo",
        "Status"
    ):
        tabela.heading(coluna, text=coluna)
        tabela.column(coluna, width=120)

    tabela.pack(fill="both", expand=True)

    tabela.bind(
        "<<TreeviewSelect>>",
        selecionar_consulta
    )

    atualizar_combobox()
    atualizar_tabela()