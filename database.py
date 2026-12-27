import sqlite3

conexao = sqlite3.connect('carteirapro.db')

cursor = conexao.cursor()
cursor.execute("""
    create table IF NOT EXISTS clientes(
        IdNome  integer PRIMARY KEY AUTOINCREMENT,
        nome  text  NOT NULL,
        telefone  text NOT NULL,
        endereco  text NOT NULL,
        cep  text,
    )
""")
cursor.execute('''
    create table IF NOT EXISTS emprestimos(
        ValorInicio int,
        ValorFinal int,
        TaxaJuros text
    )
''')

conexao.commit()

