import tkinter as tk
from tkinter import ttk, messagebox

from prontuario import (
    carregar_prontuarios,
    salvar_prontuarios
)

from animais import carregar_animais


def menu_prontuario():

    janela = tk.Toplevel()

    janela.title("Gerenciamento de Prontuários")
    janela.geometry("1000x650")
    janela.configure(bg="#160029")

    def atualizar_animais():
        combo_animal["values"] = [
            f"{a['id_animal']} - {a['nome']}"
            for a in carregar_animais()
        ]

    def limpar_campos():
        combo_animal.set("")
        entry_exame.delete(0, tk.END)
        entry_medicamento.delete(0, tk.END)
        txt_observacao.delete(
            "1.0",
            tk.END
        )

    def atualizar_tabela():
        for item in tabela.get_children():
            tabela.delete(item)
        prontuarios = carregar_prontuarios()
        for p in prontuarios:

            tabela.insert(
                "",
                tk.END,
                values=(
                    p["nome_animal"],
                    p["exame"],
                    p["medicamento"],
                    p["observacao"]
                )
            )

    def cadastrar():
        try:
            animal = combo_animal.get()
            if animal == "":
                raise Exception()
            id_animal = int(
                animal.split(" - ")[0]
            )
            nome_animal = animal.split(
                " - ",
                1
            )[1]
            prontuarios = carregar_prontuarios()
            novo = {
                "id_animal": id_animal,
                "nome_animal": nome_animal,
                "exame": entry_exame.get(),
                "medicamento": entry_medicamento.get(),
                "observacao": txt_observacao.get(
                    "1.0",
                    tk.END
                ).strip()
            }

            prontuarios.append(novo)
            salvar_prontuarios(
                prontuarios
            )
            atualizar_tabela()
            limpar_campos()
            messagebox.showinfo(
                "Sucesso",
                "Prontuário criado!"
            )
        except:
            messagebox.showerror(
                "Erro",
                "Preencha os campos."
            )

    def selecionar(event):
        item = tabela.focus()
        if not item:
            return
        valores = tabela.item(item)["values"]
        nome_animal = valores[0]
        prontuarios = carregar_prontuarios()
        for p in prontuarios:
            if (
                p["nome_animal"]
                == nome_animal
            ):
                combo_animal.set(
                    f"{p['id_animal']} - {p['nome_animal']}"
                )
                entry_exame.delete(
                    0,
                    tk.END
                )
                entry_exame.insert(
                    0,
                    p["exame"]
                )
                entry_medicamento.delete(
                    0,
                    tk.END
                )
                entry_medicamento.insert(
                    0,
                    p["medicamento"]
                )
                txt_observacao.delete(
                    "1.0",
                    tk.END
                )
                txt_observacao.insert(
                    "1.0",
                    p["observacao"]
                )
                break

    def editar():
        item = tabela.focus()
        if not item:
            messagebox.showwarning(
                "Aviso",
                "Selecione um prontuário."
            )
            return
        valores = tabela.item(item)["values"]
        prontuarios = carregar_prontuarios()
        for p in prontuarios:
            if (
                p["nome_animal"]
                == valores[0]
                and
                p["exame"]
                == valores[1]
            ):
                animal = combo_animal.get()
                p["id_animal"] = int(
                    animal.split(" - ")[0]
                )
                p["nome_animal"] = animal.split(
                    " - ",
                    1
                )[1]
                p["exame"] = entry_exame.get()
                p["medicamento"] = (
                    entry_medicamento.get()
                )
                p["observacao"] = (
                    txt_observacao.get(
                        "1.0",
                        tk.END
                    ).strip()
                )
                break
        salvar_prontuarios(
            prontuarios
        )
        atualizar_tabela()
        messagebox.showinfo(
            "Sucesso",
            "Prontuário atualizado!"
        )

    def excluir():
        item = tabela.focus()
        if not item:
            messagebox.showwarning(
                "Aviso",
                "Selecione um prontuário."
            )
            return
        resposta = messagebox.askyesno(
            "Confirmar",
            "Deseja excluir?"
        )
        if not resposta:
            return
        valores = tabela.item(item)["values"]
        prontuarios = carregar_prontuarios()
        for p in prontuarios:
            if (
                p["nome_animal"]
                == valores[0]
                and
                p["exame"]
                == valores[1]
            ):
                prontuarios.remove(p)
                break

        salvar_prontuarios(
            prontuarios
        )
        atualizar_tabela()
        limpar_campos()
        messagebox.showinfo(
            "Sucesso",
            "Prontuário excluído!"
        )

    def buscar():
        texto = entry_busca.get().lower()
        for item in tabela.get_children():
            tabela.delete(item)
        prontuarios = carregar_prontuarios()
        for p in prontuarios:
            if texto in p["nome_animal"].lower():
                tabela.insert(
                    "",
                    tk.END,
                    values=(
                        p["nome_animal"],
                        p["exame"],
                        p["medicamento"],
                        p["observacao"]
                    )
                )

    tk.Label(
        janela,
        text="Gerenciamento de Prontuários",
        font=("Georgia", 28, "bold"),
        bg="#160029",
        fg="#F5E9E2",
    ).pack(pady=10)

    frame_form = tk.Frame(
        janela,
        bg="#160029"
    )

    frame_form.pack(pady=10)

    tk.Label(
        frame_form,
        text="Animal",
        bg="#160029",
        fg="white"
    ).grid(row=0, column=0, padx=5, pady=5)

    combo_animal = ttk.Combobox(
        frame_form,
        width=35
    )

    combo_animal.grid(
        row=0,
        column=1,
        padx=5,
        pady=5
    )

    tk.Label(
        frame_form,
        text="Exame",
        bg="#160029",
        fg="white"
    ).grid(row=1, column=0, padx=5, pady=5)

    entry_exame = tk.Entry(
        frame_form,
        width=38
    )

    entry_exame.grid(
        row=1,
        column=1
    )

    tk.Label(
        frame_form,
        text="Medicamento",
        bg="#160029",
        fg="white"
    ).grid(row=2, column=0, padx=5, pady=5)

    entry_medicamento = tk.Entry(
        frame_form,
        width=38
    )

    entry_medicamento.grid(
        row=2,
        column=1
    )

    tk.Label(
        frame_form,
        text="Observação",
        bg="#160029",
        fg="white"
    ).grid(row=3, column=0, padx=5, pady=5)

    txt_observacao = tk.Text(
        frame_form,
        width=30,
        height=5
    )

    txt_observacao.grid(
        row=3,
        column=1,
        pady=5
    )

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
            "Animal",
            "Exame",
            "Medicamento",
            "Observação"
        ),
        show="headings"
    )

    for coluna in (
        "Animal",
        "Exame",
        "Medicamento",
        "Observação"
    ):
        tabela.heading(
            coluna,
            text=coluna
        )

        tabela.column(
            coluna,
            width=220
        )

    tabela.pack(
        fill="both",
        expand=True
    )

    tabela.bind(
        "<<TreeviewSelect>>",
        selecionar
    )

    atualizar_animais()
    atualizar_tabela()