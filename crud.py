import sqlite3 as lite
import pandas as pd
bd = lite.connect('dados.db')

# Função INSERT

# Inserir categoria

def inserir_categoria(i):
    with bd:
        cur = bd.cursor()
        query = "INSERT  OR IGNORE INTO  Categoria (nome) VALUES (?)"
        cur.execute(query, i)



# Inserir receitas


def inserir_receita(i):
    with bd:
        cur = bd.cursor()
        query = "INSERT INTO  Receitas (categoria,adicionado_em,valor) VALUES (?,?,?)"
        cur.execute(query, i)

# Inserir gastos

def inserir_gastos(i):
    with bd:
        cur = bd.cursor()
        query = "INSERT INTO Gastos(categoria,retirado_em,valor) VALUES (?,?,?)"
        cur.execute(query, i)

# Função DELETE

# excluir receitas
def delete_receitas(i):
    with bd:
        cur = bd.cursor()
        query = "DELETE FROM Receitas WHERE id=?"
        cur.execute(query, i)

# excluir gastos
def delete_gastos(i):
    with bd:
        cur = bd.cursor()
        query = "DELETE FROM Gastos WHERE id=?"
        cur.execute(query, i)

# Funções para ver dados


def ver_categoria():
    lista_item = []

    with bd:
        cur = bd.cursor()
        cur.execute('SELECT * FROM Categoria')
        linha = cur.fetchall()
        for l in linha:
            lista_item.append(l)
    return lista_item


def ver_receitas():
    lista_item = []

    with bd:
        cur = bd.cursor()
        cur.execute('SELECT * FROM Receitas')
        linha = cur.fetchall()
        for l in linha:
            lista_item.append(l)
    return lista_item


def ver_gastos():
    lista_item = []

    with bd:
        cur = bd.cursor()
        cur.execute('SELECT * FROM Gastos')
        linha = cur.fetchall()
        for l in linha:
            lista_item.append(l)
    return lista_item
def tabela():
    gastos = ver_gastos()
    receitas = ver_receitas()
    tabela_lista = []
    for i in gastos:
        tabela_lista.append(i)
    for i in receitas:
        tabela_lista.append(i)
    return tabela_lista    
#função para dados do grafico de barras

def bar_valores():
    receitas = ver_receitas()
    receitas_lista= []
    
    for i in receitas :
        receitas_lista.append(i[3])
    receita_total = sum(receitas_lista)
    
    #Despesas total
    gastos = ver_gastos()
    gastos_lista=[]
    for i in gastos:
        gastos_lista.append(i[3])
    gastos_total = sum (gastos_lista)
    
    #saldo total
    
    saldo_total = receita_total - gastos_total
    return[receita_total,gastos_total,saldo_total]

def pie_valores():
    gastos = ver_gastos
    tabela_lista = []
    for i in gastos:
        tabela_lista.append(i)
    dataframe= pd.DataFrame(tabela_lista,columns = ['id','Categorias'])