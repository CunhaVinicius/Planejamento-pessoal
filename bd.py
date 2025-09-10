import sqlite3 as lite 
import os

def criar_banco_dados():
    """
    Função para criar o banco de dados e tabelas
    """
    print("Iniciando criação do banco de dados...")
    
    # Remove o arquivo antigo se existir
    if os.path.exists('dados.db'):
        os.remove('dados.db')
        print("Arquivo antigo removido!")
    
    try:
        # Conexão banco de dados
        bd = lite.connect('dados.db')
        cur = bd.cursor()
        
        print("Criando tabelas...")
        
        # Tabela Categoria
        cur.execute("CREATE TABLE Categoria (id INTEGER PRIMARY KEY AUTOINCREMENT, nome TEXT UNIQUE)")
        print("✓ Tabela Categoria criada!")
        
        # Tabela Receitas
        cur.execute("CREATE TABLE Receitas (id INTEGER PRIMARY KEY AUTOINCREMENT, categoria TEXT, adicionado_em DATE, valor DECIMAL CHECK(valor > 0))")
        print("✓ Tabela Receitas criada!")
        
        # Tabela Gastos
        cur.execute("CREATE TABLE Gastos (id INTEGER PRIMARY KEY AUTOINCREMENT, categoria TEXT, retirado_em DATE, valor DECIMAL CHECK(valor > 0))")
        print("✓ Tabela Gastos criada!")
        
        # Inserir algumas categorias padrão
        categorias = [
            'Salário', 'Freelance', 'Investimentos',  # Receitas
            'Alimentação', 'Transporte', 'Moradia',   # Gastos
            'Saúde', 'Educação', 'Lazer', 'Outros'    # Gastos
        ]
        
        for categoria in categorias:
            try:
                cur.execute("INSERT INTO Categoria (nome) VALUES (?)", (categoria,))
            except:
                pass  # Se já existir, ignora
        
        print("✓ Categorias padrão inseridas!")
        
        bd.commit()
        bd.close()
        
        print("\n" + "="*50)
        print("✅ BANCO DE DADOS CRIADO COM SUCESSO!")
        print("✅ Arquivo 'dados.db' gerado!")
        print("✅ Tabelas e categorias padrão criadas!")
        print("="*50)
        
        return True
        
    except Exception as e:
        print(f"\n❌ ERRO ao criar banco de dados: {e}")
        return False

# Executar apenas se este arquivo for rodado diretamente
if __name__ == "__main__":
    criar_banco_dados()
    
    # Pausa para ver o resultado (apenas no Windows)
    if os.name == 'nt':
        input("\nPressione Enter para sair...")