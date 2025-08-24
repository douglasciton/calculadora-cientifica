import tkinter as tk
from tkinter import messagebox
import operacoes
import re

# Histórico de cálculos
historico = []

# Função para avaliar a expressão digitada


def avaliar_expressao(expr):
    try:
        expr = re.sub(r'√\s*\(?([^)]+)\)?', r'raiz_quadrada(\1)', expr)
        expr = re.sub(r'log\(([^)]+)\)', r'logaritmo(\1)', expr)
        expr = re.sub(r'sin\(([^)]+)\)', r'seno(\1)', expr)
        expr = re.sub(r'cos\(([^)]+)\)', r'cosseno(\1)', expr)
        expr = re.sub(r'tan\(([^)]+)\)', r'tangente(\1)', expr)
        expr = re.sub(r'(\d+)\s*\^\s*(\d+)', r'potencia(\1,\2)', expr)

        resultado = eval(expr, {"__builtins__": None}, vars(operacoes))
        return str(round(resultado, 4))
    except Exception as e:
        return f"Erro: {str(e)}"


# Interface gráfica
janela = tk.Tk()
janela.title("Calculadora Científica")
janela.geometry("400x750")  # Altura ajustada para comportar histórico
janela.resizable(False, False)
janela.configure(bg="#2e2e2e")  # Modo escuro

expressao = ""

# Layout responsivo
for i in range(5):
    janela.columnconfigure(i, weight=1)
janela.rowconfigure(0, weight=0)

# Funções de controle


def atualizar_display(valor):
    global expressao
    expressao += valor
    display_var.set(expressao)


def limpar():
    global expressao
    expressao = ""
    display_var.set("")


def apagar():
    global expressao
    expressao = expressao[:-1]
    display_var.set(expressao)


def calcular():
    global expressao
    resultado = avaliar_expressao(expressao)
    historico.append(f"{expressao} = {resultado}")
    historico_box.insert(tk.END, f"{expressao} = {resultado}")
    display_var.set(resultado)
    expressao = ""


def limpar_historico():
    resposta = messagebox.askyesno(
        "Confirmar", "Deseja realmente apagar o histórico?")
    if resposta:
        historico.clear()
        historico_box.delete(0, tk.END)
        messagebox.showinfo("Histórico apagado",
                            "O histórico foi limpo com sucesso.")


# Display
display_var = tk.StringVar()
display = tk.Entry(
    janela,
    textvariable=display_var,
    font=("Arial", 24),
    bd=10,
    relief="sunken",
    justify="right",
    bg="#1e1e1e",
    fg="white",
    insertbackground="white"
)
display.grid(row=0, column=0, columnspan=5, padx=10, pady=20, sticky="ew")

# Botões
botoes = [
    ['7', '8', '9', '/', '√'],
    ['4', '5', '6', '*', 'log'],
    ['1', '2', '3', '-', 'sin'],
    ['0', '.', '+', '(', ')'],
    ['cos', 'tan', 'AC', '=', '←']
]

for i, linha in enumerate(botoes):
    for j, texto in enumerate(linha):
        if texto == 'AC':
            comando = limpar
        elif texto == '=':
            comando = calcular
        elif texto == '←':
            comando = apagar
        else:
            def comando(t=texto): return atualizar_display(t)

        bg_color = "#00aaff" if texto == '=' else "#3c3c3c"

        tk.Button(
            janela,
            text=texto,
            width=6,
            height=2,
            font=("Arial", 18),
            command=comando,
            bg=bg_color,
            fg="white",
            activebackground="#5c5c5c",
            activeforeground="white"
        ).grid(row=i+1, column=j, padx=8, pady=8)

# Histórico de cálculos
historico_label = tk.Label(
    janela,
    text="Histórico de Cálculos",
    font=("Arial", 14),
    bg="#2e2e2e",
    fg="white"
)
historico_label.grid(row=6, column=0, columnspan=5, pady=(10, 0))

historico_box = tk.Listbox(
    janela,
    font=("Arial", 14),
    bg="#1e1e1e",
    fg="white",
    height=3,
    bd=5,
    relief="sunken"
)
historico_box.grid(row=7, column=0, columnspan=5,
                   padx=10, pady=(0, 10), sticky="ew")

btn_limpar_historico = tk.Button(
    janela,
    text="Limpar Histórico",
    font=("Arial", 14),
    command=limpar_historico,
    bg="#aa0000",
    fg="white",
    activebackground="#cc0000",
    activeforeground="white"
)
btn_limpar_historico.grid(row=8, column=0, columnspan=5,
                          padx=10, pady=(0, 20), sticky="ew")

janela.mainloop()
