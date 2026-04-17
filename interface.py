import tkinter as tk
from tkinter import filedialog, messagebox, Menu
import time
import os
from printer_service import obter_impressora_padrao, imprimir_arquivo

class AppImpressao(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Batch PDF Printer")
        self.geometry("500x500")
        self.lista_arquivos = []

        self.configure(padx=20, pady=20)

        # Info da Impressora
        self.lbl_impressora = tk.Label(self, text=f"Impressora: {obter_impressora_padrao()}", font=("Arial", 10, "italic"))
        self.lbl_impressora.pack(pady=(0, 10))

        # Lista Visual (Listbox)
        self.box_arquivos = tk.Listbox(self, selectmode=tk.SINGLE, height=15)
        self.box_arquivos.pack(fill=tk.BOTH, expand=True, pady=10)
        
        # --- NOVO: Vínculo do Botão Direito ---
        self.box_arquivos.bind("<Button-3>", self.mostrar_menu_contexto)
        
        # Criando o Menu de Contexto
        self.menu_popup = Menu(self, tearoff=0)
        self.menu_popup.add_command(label="Remover da Fila", command=self.remover_item_selecionado)

        # Container para Botões de Carga e Limpeza
        frame_topo = tk.Frame(self)
        frame_topo.pack(fill=tk.X, pady=5)

        self.btn_carregar = tk.Button(frame_topo, text=" + Adicionar PDFs", command=self.carregar_arquivos, bg="#e1e1e1")
        self.btn_carregar.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=2)

        self.btn_limpar = tk.Button(frame_topo, text="Limpar Lista", command=self.limpar_lista)
        self.btn_limpar.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=2)

        # Container para Botões de Impressão
        frame_print = tk.LabelFrame(self, text=" Ações de Impressão ", padx=10, pady=10)
        frame_print.pack(fill=tk.X, pady=10)

        self.btn_subir = tk.Button(frame_print, text="Imprimir: Cima p/ Baixo ↓", 
                                   command=lambda: self.processar_fila(reverso=False), 
                                   bg="#4CAF50", fg="white", font=("Arial", 9, "bold"))
        self.btn_subir.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=5)

        self.btn_descer = tk.Button(frame_print, text="Imprimir: Baixo p/ Cima ↑", 
                                    command=lambda: self.processar_fila(reverso=True), 
                                    bg="#2196F3", fg="white", font=("Arial", 9, "bold"))
        self.btn_descer.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=5)

    # --- NOVAS FUNÇÕES PARA O MENU DE CONTEXTO ---
    
    def mostrar_menu_contexto(self, event):
        """Faz o menu aparecer na posição do mouse se houver um item sob ele."""
        # Seleciona automaticamente o item sob o mouse ao clicar com o direito
        index = self.box_arquivos.nearest(event.y)
        if index >= 0:
            self.box_arquivos.selection_clear(0, tk.END)
            self.box_arquivos.selection_set(index)
            self.box_arquivos.activate(index)
            # Mostra o menu
            self.menu_popup.tk_popup(event.x_root, event.y_root)

    def remover_item_selecionado(self):
        """Remove o item selecionado tanto da lista visual quanto da lista de caminhos."""
        selecao = self.box_arquivos.curselection()
        if selecao:
            index = selecao[0]
            # Remove da lista de controle de caminhos
            del self.lista_arquivos[index]
            # Remove da interface visual
            self.box_arquivos.delete(index)

    # --- FUNÇÕES EXISTENTES ---

    def carregar_arquivos(self):
        arquivos = filedialog.askopenfilenames(title="Escolha os PDFs", filetypes=[("PDFs", "*.pdf")])
        if arquivos:
            for arq in arquivos:
                self.lista_arquivos.append(arq)
                self.box_arquivos.insert(tk.END, os.path.basename(arq))

    def limpar_lista(self):
        self.lista_arquivos = []
        self.box_arquivos.delete(0, tk.END)

    def processar_fila(self, reverso=False):
        if not self.lista_arquivos:
            messagebox.showwarning("Aviso", "A lista está vazia!")
            return

        fila_trabalho = list(self.lista_arquivos)
        if reverso:
            fila_trabalho.reverse()

        sucesso = 0
        for pdf in fila_trabalho:
            if imprimir_arquivo(pdf):
                sucesso += 1
                time.sleep(0.5) 
        
        messagebox.showinfo("Sucesso", f"{sucesso} arquivos enviados.")
        self.limpar_lista()