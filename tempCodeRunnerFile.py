 titulo.configure(text='Novo cliente')
    entrada_nome = customtkinter.CTkEntry(
        area_principal,
        placeholder_text="Nome do cliente",
        width=300,height=40
    )

    entrada_cpf = customtkinter.CTkEntry(
        area_principal,
        placeholder_text='Cpf',
        width=300,
        height=40        
    )
    entrada_endereco= customtkinter.CTkEntry(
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
    butao_enviar = customtkinter.CTkButton(
            area_principal,
            text='Cadastrar',
            width=200,
            height=45,
            corner_radius=10,
            font=("Arial", 20, "bold"),
            command=pegar_dados_cliente()
        
            
        )
#--------------organicacao dos botoes---------------------
    entrada_nome.grid(
        row=1,
        column=0,
        padx=20,
        pady=10
    )

    entrada_cpf.grid(
        row=3,
        column =0,
        padx=20,
        pady = 10
    )
    entrada_endereco.grid(
        row = 4,
        column= 0,
        padx=20,
        pady=10
        
    )
    entrada_cep.grid(
        row=5,
        column=0,
        padx=20,
        pady=10
    )
    
    butao_enviar.grid(
        row = 6,
        column=0,
        pady=10
    )