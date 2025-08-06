import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3

# --- BANCO DE DADOS ---

def conectar():
    return sqlite3.connect("cliente.db")

def criar_tabela():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS clientes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            email TEXT,
            telefone TEXT
        )
    """)
    conn.commit()
    conn.close()

def inserir_cliente(nome, email, telefone):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO clientes (nome, email, telefone) VALUES (?, ?, ?)", (nome, email, telefone))
    conn.commit()
    conn.close()

def listar_clientes():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM clientes")
    clientes = cursor.fetchall()
    conn.close()
    return clientes

def deletar_cliente(cliente_id):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM clientes WHERE id = ?", (cliente_id,))
    conn.commit()
    conn.close()



criar_tabela()

def adicionar():
    nome = nome_var.get()
    email = email_var.get()
    telefone = telefone_var.get()
    if nome:
        inserir_cliente(nome, email, telefone)
        listar()
        nome_var.set("")
        email_var.set("")
        telefone_var.set("")
    else:
        messagebox.showwarning("Aviso", "Nome é obrigatório.")

def listar():
    for i in tree.get_children():
        tree.delete(i)
    for row in listar_clientes():
        tree.insert("", "end", values=row)

def deletar():
    item = tree.selection()
    if item:
        cliente_id = tree.item(item[0])['values'][0]
        deletar_cliente(cliente_id)
        listar()
    else:
        messagebox.showwarning("Aviso", "Selecione um cliente para deletar.")

# Janela principal
janela = tk.Tk()
janela.title("Gerenciador de Clientes")
janela.geometry("600x400")

# Variáveis de entrada
nome_var = tk.StringVar()
email_var = tk.StringVar()
telefone_var = tk.StringVar()

tk.Label(janela, text="Nome").pack()
tk.Entry(janela, textvariable=nome_var).pack()

tk.Label(janela, text="Email").pack()
tk.Entry(janela, textvariable=email_var).pack()

tk.Label(janela, text="Telefone").pack()
tk.Entry(janela, textvariable=telefone_var).pack()

tk.Button(janela, text="Adicionar", command=adicionar).pack(pady=5)
tk.Button(janela, text="Deletar", command=deletar).pack()


tree = ttk.Treeview(janela, columns=("ID", "Nome", "Email", "Telefone"), show="headings")
for col in ("ID", "Nome", "Email", "Telefone"):
    tree.heading(col, text=col)
    tree.column(col, width=100)
tree.pack(expand=True, fill="both")

listar()
janela.mainloop()
