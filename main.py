import tkinter as tk
from tkinter import messagebox

from interfaces.interface_animais import menu_animais
from interfaces.interface_tutores import menu_tutor
from interfaces.interface_veterinarios import menu_veterinarios
from interfaces.interface_consultas import menu_consultas
from interfaces.interface_prontuarios import menu_prontuario


def abrir_animais():
    menu_animais()

def abrir_tutores():
    menu_tutor()

def abrir_veterinarios():
    menu_veterinarios()

def abrir_consultas():
    menu_consultas()

def abrir_prontuario():
    try:
        menu_prontuario()
    except Exception as e:
        print("ERRO:", e)
        import traceback
        traceback.print_exc()

def sair():
    janela.destroy()

janela = tk.Tk()

janela.title("PIBBLEVET")
janela.geometry("600x650")
janela.resizable(True, True)
janela.configure(bg="#160029")


titulo = tk.Label(
    janela,
    text="PIBBLEVET",
    font=("Georgia", 28, "bold"),
    fg="#F5E9E2",
    bg="#160029"
)
titulo.pack(pady=(30, 5))


subtitulo = tk.Label(
    janela,
    text="Sistema de Gerenciamento Veterinário",
    font=("Segoe UI", 11),
    fg="#E3B5A4",
    bg="#160029"
)
subtitulo.pack(pady=(0, 30))


botao_animais = tk.Button(
    janela,
    text="Gerenciar Animais",
    font=("Segoe UI", 12, "bold"),
    width=25,
    height=2,
    bg="#F5E9E2",
    fg="#773344",
    activebackground="#E3B5A4",
    activeforeground="#160029",
    relief="flat",
    cursor="hand2",
    command=abrir_animais
)
botao_animais.pack(pady=8)


botao_tutores = tk.Button(
    janela,
    text="Gerenciar Tutores",
    font=("Segoe UI", 12, "bold"),
    width=25,
    height=2,
    bg="#E3B5A4",
    fg="#773344",
    activebackground="#D44D5C",
    activeforeground="#F5E9E2",
    relief="flat",
    cursor="hand2",
    command=abrir_tutores
)
botao_tutores.pack(pady=8)


botao_vets = tk.Button(
    janela,
    text="Gerenciar Veterinários",
    font=("Segoe UI", 12, "bold"),
    width=25,
    height=2,
    bg="#D44D5C",
    fg="#F5E9E2",
    activebackground="#773344",
    activeforeground="#F5E9E2",
    relief="flat",
    cursor="hand2",
    command=abrir_veterinarios
)
botao_vets.pack(pady=8)


botao_consultas = tk.Button(
    janela,
    text="Agendar Consultas",
    font=("Segoe UI", 12, "bold"),
    width=25,
    height=2,
    bg="#773344",
    fg="#F5E9E2",
    activebackground="#D44D5C",
    activeforeground="#F5E9E2",
    relief="flat",
    cursor="hand2",
    command=abrir_consultas
)
botao_consultas.pack(pady=8)


botao_prontuarios = tk.Button(
    janela,
    text="Gerenciar Prontuários",
    font=("Segoe UI", 12, "bold"),
    width=25,
    height=2,
    bg="#160029",
    fg="#F5E9E2",
    activebackground="#773344",
    activeforeground="#F5E9E2",
    relief="solid",
    bd=1,
    cursor="hand2",
    command=abrir_prontuario
)
botao_prontuarios.pack(pady=8)


botao_sair = tk.Button(
    janela,
    text="Sair",
    font=("Segoe UI", 12, "bold"),
    width=25,
    height=2,
    bg="#773344",
    fg="#F5E9E2",
    activebackground="#D44D5C",
    activeforeground="#F5E9E2",
    relief="flat",
    cursor="hand2",
    command=janela.destroy
)
botao_sair.pack(pady=(25, 10))


janela.mainloop()