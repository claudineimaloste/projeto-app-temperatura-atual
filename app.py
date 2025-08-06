import customtkinter as ctk
from temperatura import obter_temperatura

ctk.set_appearance_mode("System")
ctk.set_default_color_theme("dark-blue")

# tela
janela = ctk.CTk()
class Aplication:
    def __init__(self):
        self.janela = janela
        self.tela()
        self.componentes()        
        janela.mainloop()
    def tela(self):
        self.janela.title("Consulta de Temperatura")
        self.janela.geometry('400x350')
        self.janela.resizable(False,False)
    
    def componentes(self):
        self.label_titulo = ctk.CTkLabel(self.janela,text="Consulta Clima",
                                         font=("arial",20))
        self.label_titulo.pack(pady=10)

        self.label_cidade = ctk.CTkLabel(self.janela,text="Informe a cidade",
                                         font=("Arial",16))
        self.label_cidade.pack(pady=5)

        self.entry_cidade = ctk.CTkEntry(self.janela,
                                         placeholder_text="Ex: São Paulo")
        self.entry_cidade.pack(pady=5)

        self.botao = ctk.CTkButton(self.janela, text="Consultar",command=self.consultar )
        self.botao.pack(pady=10)

        self.resultado = ctk.CTkLabel(self.janela, text="", font=("Arial", 14))
        self.resultado.pack(pady=20)

        self.botao_limpar = ctk.CTkButton(self.janela, text="Limpar",
                                   command=self.limpar_campos)
        self.botao_limpar.pack(pady=10)


    def limpar_campos(self):
        self.entry_cidade.delete(0, ctk.END)
        self.resultado.configure(text="")

    def consultar(self):
        cidade = self.entry_cidade.get()
        if cidade == "":
            return self.resultado.configure(text="Digite uma cidade válida")
        else:
            texto_resultado = obter_temperatura(cidade)
            self.resultado.configure(text=texto_resultado)

app = Aplication()