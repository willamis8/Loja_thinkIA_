# ...existing code...
import logging
import os
import sys
import tkinter as tk  # <-- adicionado

# Garantir que o diretório do arquivo atual esteja em sys.path para que
# imports locais (views, db_init, db) funcionem independentemente do CWD.
current_dir = os.path.dirname(os.path.abspath(__file__))
if current_dir not in sys.path:
    sys.path.insert(0, current_dir)

# --- Imports robustos para rodar como script ou como pacote ---
try:
    # quando executado como pacote (python -m thinkIA.main)
    from .views.dashboard_view import Dashboard
    from .views.clientes_view import ListaClientes
    from .views.pedidos_view import PedidoForm
except Exception:
    # quando executado como script direto (python main.py)
    from views.dashboard_view import Dashboard
    from views.clientes_view import ListaClientes
    from views.pedidos_view import PedidoForm

try:
    # quando executado como pacote (python -m thinkIA.main)
    from .db_init import init_db
    from .db import execute
except Exception:
    # quando executado como script direto (python main.py)
    from db_init import init_db
    from db import execute
# ...existing code...

# Configuração do log
if not os.path.exists("logs"):
    os.makedirs("logs")
logging.basicConfig(filename="logs/app.log", level=logging.INFO, format="%(asctime)s - %(message)s")

# Inicializa banco de dados
init_db()


class MainApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Sistema ThinkIA - Gerenciador de Vendas")
        self.geometry("800x600")

        self.container = tk.Frame(self)
        self.container.pack(fill="both", expand=True)
        self.current_view = None

        self.create_menu()
        self.show_dashboard()  # Chama Dashboard ao iniciar

    def create_menu(self):
        menubar = tk.Menu(self)

        # Menu Dashboard
        menu_dashboard = tk.Menu(menubar, tearoff=0)
        menu_dashboard.add_command(label="Visualizar Dashboard", command=self.show_dashboard)
        menubar.add_cascade(label="Dashboard", menu=menu_dashboard)

        # Menu Cadastros
        menu_cadastros = tk.Menu(menubar, tearoff=0)
        menu_cadastros.add_command(label="Lista de Clientes", command=self.show_clientes)
        menu_cadastros.add_command(label="Novo Pedido", command=self.show_novo_pedido)
        menubar.add_cascade(label="Cadastros", menu=menu_cadastros)

        # Menu Relatórios
        # menu_relatorios = tk.Menu(menubar, tearoff=0)
        # menu_relatorios.add_command(label="Relatório de Vendas", command=self.show_relatorios)
        # menubar.add_cascade(label="Relatórios", menu=menu_relatorios) # Descomente se for usar

        menu_outros = tk.Menu(menubar, tearoff=0)
        # menu_outros.add_command(label="Histórico", command=self.show_historico) # Descomente se for usar
        menu_outros.add_command(label="Sair", command=self.quit)
        menubar.add_cascade(label="Sistema", menu=menu_outros)

        self.config(menu=menubar)

    def switch_view(self, new_view_class):
        """Alterna a view principal, destruindo a anterior."""
        if self.current_view:
            self.current_view.destroy()

        # Cria a nova view no container
        # Views que herdam de tk.Frame devem ser instanciadas aqui
        self.current_view = new_view_class(self.container)
        self.current_view.pack(fill="both", expand=True)

    # --- Funções de Navegação ---
    def show_dashboard(self):
        # Dashboard é uma Toplevel (nova janela)
        Dashboard(self)

    def show_clientes(self):
        # ListaClientes é uma Frame, substitui a view atual no container
        self.switch_view(ListaClientes)

    def show_novo_pedido(self):
        # PedidoForm é Toplevel (nova janela)
        PedidoForm(self)

    # Remova ou comente as funções abaixo se os arquivos correspondentes não existirem
    # def show_relatorios(self):
    #     self.switch_view(Relatorios)

    # def show_historico(self):
    #     self.switch_view(Historico)


if __name__ == "__main__":
    app = MainApp()
    app.mainloop()