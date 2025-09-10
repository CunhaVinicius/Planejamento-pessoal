import sqlite3 as lite 

# Conexão banco de dados
bd = lite.connect('dados.db')

# Tabela categoria (MELHORADA)
with bd:
    cur = bd.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS Categoria (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT UNIQUE  # Só isso já evita duplicatas!
        )
    """)
    
# Tabela Receitas (MELHORADA)
with bd:
    cur = bd.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS Receitas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            categoria TEXT,
            adicionado_em DATE,
            valor DECIMAL CHECK(valor > 0)  # Não deixa valor negativo!
        )
    """)
    
# Tabela Gastos (MELHORADA)
with bd:
    cur = bd.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS Gastos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            categoria TEXT,
            retirado_em DATE,
            valor DECIMAL CHECK(valor > 0)  # Não deixa valor negativo!
        )
    """)