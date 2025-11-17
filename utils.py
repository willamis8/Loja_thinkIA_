# utils.py
import logging
from tkinter import messagebox
from db import execute

def setup_logging():
    logging.basicConfig(filename="app.log", level=logging.INFO,
                        format="%(asctime)s - %(levelname)s - %(message)s")

def show_info(msg: str):
    messagebox.showinfo("Informação", msg)

def show_error(msg: str):
    messagebox.showerror("Erro", msg)

def confirm(msg: str) -> bool:
    return messagebox.askyesno("Confirmação", msg)

def analisar_pedidos() -> str:
    """
    Retorna um resumo simples dos últimos pedidos.
    Pode ser estendido para conectar a uma IA externa.
    """
    pedidos = execute("SELECT * FROM pedidos ORDER BY id DESC LIMIT 5", fetchall=True)
    if not pedidos:
        return "Sem pedidos recentes."
    resumo = []
    soma = 0.0
    cont = 0
    for p in pedidos:
        resumo.append(f"{p['data']}: R$ {p['total']:.2f}")
        soma += float(p['total'])
        cont += 1
    media = soma / cont if cont else 0.0
    texto = "Pedidos recentes:\n" + "\n".join(resumo)
    texto += f"\n\nTicket médio (últimos {cont}): R$ {media:.2f}"
    # aqui você poderia chamar um serviço externo para identificar produtos mais vendidos
    return texto
