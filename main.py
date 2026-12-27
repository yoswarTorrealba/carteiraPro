
from pydoc import text
from sqlite3 import Row
from tkinter import Button
from turtle import color, title, width

import customtkinter
from sqlalchemy import Column, column
import brazilcep
from PIL import Image

janela = customtkinter.CTk(fg_color = '#000')

#coloca nome no titulo da janela
janela.title('CarteiraPro')
#dimencio da tela principal
janela.after(0, lambda: janela.state("zoomed"))


#menu laterar1
#------------------------------------------------------------------
menu_frames = customtkinter.CTkFrame(
    janela,
    fg_color =  '#1E293B',
    width = 260,
)
#pocicionandolo al lateral esquierdo
menu_frames.grid(
    row = 0,
    column = 0,
    sticky="ns"
    
)
#---------------------------------------------------------funcoes dos botoes 

def entrada_de_dados():
    entrada_nome = customtkinter.CTkEntry(
            area_principal,
            placeholder_text="Nome do cliente",
            width=300,
            height=40
    )
    
    entrada_telefone = customtkinter.CTkEntry(
        area_principal,
        placeholder_text='Telefone',
        width=300,
        height=40
    )
    
    entrada_endereco = customtkinter.CTkEntry(
        area_principal,
        placeholder_text='Endereco',
        width=300,
        height=40
    )
    
    entrada_cep = customtkinter.CTkEntry(
        area_principal,
        placeholder_text='Cep',
        width=300,
        height=40
    )
    entrada_cidade = customtkinter.CTkEntry(
        area_principal,
        placeholder_text='cidade',
        width=300,
        height=40
    )
    entrada_bairro = customtkinter.CTkEntry(
        area_principal,
        placeholder_text='bairro',
        width=300,
        height=40
    )
    
    entrada_rua = customtkinter.CTkEntry(
            area_principal,
            placeholder_text='rua',
            width=300,
            height=40
        )
    
    
    def verificar_cep(event=None):
        cep = entrada_cep.get()
        if len(cep) == 8:
            address = brazilcep.get_address_from_cep(cep)
            entrada_cidade.insert(0, address["city"])
            entrada_bairro.insert(0, address["district"])
            entrada_rua.insert(0, address["street"])
    entrada_cep.bind("<FocusOut>", verificar_cep)
            
            
    def verificar_entrada():
            nome_cliente = entrada_nome.get()
            telefone_cliente = entrada_telefone.get()
            endereco_cliente = entrada_endereco.get()
            cep_cliente = entrada_cep.get()
            
            if nome_cliente == '':
                print('sem texto')
            else:
                print(f'nome: {nome_cliente}')
                print(f'telefone: {telefone_cliente}')
                print(f'endereco: {endereco_cliente}')
                print(f'cep: {cep_cliente}')
    botao_enviar = customtkinter.CTkButton(
        area_principal,
        text='Cadastrar',
        width=200,
        height=45,
        corner_radius=10,
        font=("Arial", 20, "bold"),
        command=verificar_entrada
    )
    
    
    #pocisoniando botoes------------------------------------------------------------
    def label_cliente():
        texto_cliente = customtkinter.CTkLabel(
        area_principal,
        text='Cadastro cliente',
        font=("Segoe UI", 30,'bold'),
        text_color='#000'
    )
        texto_cliente.grid(
            row = 0,
            column = 0,
            padx=20,
            pady=10
        )
    label_cliente()
    entrada_nome.grid(
        row=1,
        column=0,
        padx=20,
        pady=10 
    )
    entrada_telefone.grid(
        row=2,
        column=0,
        padx=20,
        pady=10 
    )
    entrada_endereco.grid(
        row=3,
        column=0,
        padx=20,
        pady=10 
    )
    entrada_cep.grid(
        row=4,
        column=0,
        padx=20,
        pady=10 
    )
    entrada_cidade.grid(
        row=5,
        column=0,
        padx=20,
        pady=10        
    )
    entrada_bairro.grid(
        row=6,
        column=0,
        padx=20,
        pady=10        
    )
    entrada_rua.grid(
        row=7,
        column=0,
        padx=20,
        pady=10        
    )
    
    botao_enviar.grid(
        row=8,
        column=0,
        padx=20,
        pady=10
    )
#--------------------------------------------------------------------------botoes de menu lateral-------------
icone_carteira = customtkinter.CTkImage(
    light_image=Image.open("assets/icone_carteira.png"),
    size=(30, 30),
)
label_carteira = customtkinter.CTkLabel(
    menu_frames,
    text='CarteiraPro',
    text_color='#ffffff',
    font=('Arial',20,'bold'),
    compound="left",
    image=icone_carteira
)
label_carteira.grid(
    row=0,
    column = 0,
    pady = 30
)
#------icones de botoes--------------------------------------------
icone_casa = customtkinter.CTkImage(
    light_image=Image.open("assets/icone_casa.png"),
    size=(30, 30)
)

botao_inicio = customtkinter.CTkButton(
    menu_frames,
    text='Inicio',
    width=250,
    height=50,
    corner_radius=8,
    fg_color =  '#1E293B',  
    hover_color="#1D4ED8",
    text_color="#FFFFFF",
    font=("Arial", 15,'bold'),
    anchor="w",
    image=icone_casa
    
)

botao_inicio.grid(
    row = 1,
    column = 0,
    padx=5,
    pady=5,
    sticky="w"
)
icone_clientes = customtkinter.CTkImage(
    light_image=Image.open("assets/cliente.png"),
    size=(30, 30)
)

botao_clientes = customtkinter.CTkButton(
    menu_frames,
    text='Novo cliente',
    width=250,
    height=50,
    corner_radius=8,
    fg_color =  '#1E293B',  
    hover_color="#1D4ED8",
    text_color="#FFFFFF",
    font=("Arial", 15,'bold'),
    image=icone_clientes,
    anchor="w",
    command=entrada_de_dados

)
botao_clientes.grid(
    row = 2,
    column = 0,
    padx=5,
    pady=5,
    sticky="w"
)
icone_emprestimos = customtkinter.CTkImage(
    light_image=Image.open("assets/icone_emprestimo.png"),
    size=(30, 30)
)
botao_emprestimos = customtkinter.CTkButton(
    menu_frames,
    text='Emprestimos',
    width=250,
    height=50,
    corner_radius=8,
    fg_color =  '#1E293B',
    hover_color="#1D4ED8",
    text_color="#FFFFFF",
    anchor="w",
    image=icone_emprestimos,
    font=("Arial", 15,'bold')
)
botao_emprestimos.grid(
    row = 3,
    column = 0,
    padx=5,
    pady=5,
    sticky="w"
)
icone_pagamento = customtkinter.CTkImage(
    light_image=Image.open("assets/icone_pagamento.png"),
    size=(30, 30)
)
botao_pagamentos = customtkinter.CTkButton(
    menu_frames,
    text='Pagamentos',
    width=250,
    height=50,
    corner_radius=8,
    fg_color =  '#1E293B',
    hover_color="#1D4ED8",
    text_color="#FFFFFF",
    font=("Arial", 15,'bold'),
    anchor="w",
    image=icone_pagamento
)
botao_pagamentos.grid(
    row = 4,
    column = 0,
    padx=5,
    pady=5,
    sticky="w"
)
icone_relatorios = customtkinter.CTkImage(
    light_image=Image.open("assets/icone_grafico.png"),
    size=(30, 30)
)
botao_relatorio = customtkinter.CTkButton(
    menu_frames,
    text='Relatorios',
    width=250,
    height=50,
    corner_radius=8,
    fg_color =  '#1E293B',
    hover_color="#1D4ED8",
    text_color="#FFFFFF",
    image= icone_relatorios,
    anchor="w",
    font=("Arial", 15,'bold')
)
botao_relatorio.grid(
    row = 5,
    column = 0,
    padx=5,
    pady=5,
    sticky="w"
)
icone_confeguracao = customtkinter.CTkImage(
    light_image=Image.open("assets/icone_configuracao.png"),
    size=(30, 30)
)
botao_clientes_salvos = customtkinter.CTkButton(
    menu_frames,
    text='Configurações',
    width=250,
    height=50,
    corner_radius=8,
    fg_color =  '#1E293B',
    hover_color="#1D4ED8",
    text_color="#FFFFFF",
    anchor="w",
    font=("Arial", 15,'bold'),
    image=icone_confeguracao
)
botao_clientes_salvos.grid(
    row = 6,
    column = 0,
    padx=5,
    pady=5,
    sticky="w"
)


area_principal = customtkinter.CTkFrame(
    janela,
    fg_color ='#F1F5F9'
)
area_principal.grid(
    row = 0,
    column = 1,
    sticky="ewns"
)



menu_frames.grid_propagate(False)
janela.grid_rowconfigure(0, weight = 1)
janela.grid_columnconfigure(1, weight = 1)
janela.mainloop()