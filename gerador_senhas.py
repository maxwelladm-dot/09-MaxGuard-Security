import tkinter as tk
from tkinter import messagebox
import random
import string
import pyperclip 

def gerar_senha():
    caracteres = string.ascii_letters + string.digits + string.punctuation
    try:
        tamanho = int(entry_tamanho.get())
        if tamanho < 4:
            messagebox.showwarning("Aviso", "Mínimo de 4 caracteres.")
            return
    except ValueError:
        tamanho = 12

    senha = "".join(random.choice(caracteres) for i in range(tamanho))
    entry_senha.delete(0, tk.END)
    entry_senha.insert(0, senha)
    
    if tamanho < 8:
        lbl_forca.config(text="FORÇA: FRACA", fg="#e74c3c")
    elif 8 <= tamanho < 12:
        lbl_forca.config(text="FORÇA: MÉDIA", fg="#f1c40f")
    else:
        lbl_forca.config(text="FORÇA: FORTE", fg="#27ae60")

def copiar_senha():
    senha = entry_senha.get()
    if senha:
        pyperclip.copy(senha)
        messagebox.showinfo("Copiado", "Senha copiada com sucesso!")

# Interface Visual (Hacker Style)
janela = tk.Tk()
janela.title("MaxGuard v1.0")
janela.geometry("350x420")
janela.configure(bg="#121212", padx=20, pady=20)

tk.Label(janela, text="MAXGUARD SECURITY", font=("Courier", 14, "bold"), bg="#121212", fg="#00ff00").pack(pady=10)

tk.Label(janela, text="Tamanho da Senha:", bg="#121212", fg="white").pack()
entry_tamanho = tk.Entry(janela, justify='center', font=("Arial", 12), bg="#333", fg="white", insertbackground="white")
entry_tamanho.insert(0, "12")
entry_tamanho.pack(pady=5)

btn_gerar = tk.Button(janela, text="GERAR SENHA", command=gerar_senha, 
                      bg="#00ff00", fg="black", font=("Arial", 10, "bold"), pady=8, cursor="hand2")
btn_gerar.pack(fill="x", pady=10)

entry_senha = tk.Entry(janela, font=("Consolas", 14), justify='center', bd=0, bg="#1e1e1e", fg="#00ff00")
entry_senha.pack(fill="x", pady=10, ipady=8)

lbl_forca = tk.Label(janela, text="FORÇA: ---", font=("Arial", 10, "bold"), bg="#121212", fg="gray")
lbl_forca.pack()

btn_copiar = tk.Button(janela, text="COPIAR PARA ÁREA DE TRANSFERÊNCIA", command=copiar_senha, 
                       bg="#333", fg="white", font=("Arial", 8), cursor="hand2")
btn_copiar.pack(pady=20)

janela.mainloop()