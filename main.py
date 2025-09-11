from tkinter import *
from tkinter import Tk, ttk
from tkinter import messagebox
from tkcalendar import Calendar, DateEntry
from datetime import date
from PIL import Image, ImageTk
from tkinter.ttk import Progressbar
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from groq import Groq
from config import GROQ_API_KEY
import matplotlib.pyplot as plt
import random
import requests
import json
from matplotlib.figure import Figure
from datetime import datetime
# importando funções da view
from crud import bar_valores, inserir_categoria, ver_categoria, inserir_receita, inserir_gastos, tabela, delete_gastos, delete_receitas


# cores
co0 = "#2e2d2b"  # Preta
co1 = "#feffff"  # branca
co2 = "#4fa882"  # verde marinho
co3 = "#38576b"  # azul escuro
co4 = "#403d3d"   # cinza
co5 = "#e06636"   # laranja
co6 = "#038cfc"   # azul claro
co7 = "#3fbfb9"   # azul baby
co8 = "#263238"   # azul mais escuro
co9 = "#e9edf5"   # gelo

colors = ['#5588bb', '#66bbbb', '#99bb55',
          '#ee9944', '#444466', '#bb5555', '#feffff']

client = Groq(api_key=GROQ_API_KEY)
# criação da janela

janela = Tk()
janela.title()
janela.geometry('900x650')
janela.configure(background=co0)
janela.resizable(width=FALSE, height=FALSE)

style = ttk.Style(janela)
style.theme_use("clam")

# criando fraems/divisão da janela
frameCima = Frame(janela, width=1043, height=50, bg=co1, relief="flat")
frameCima.grid(row=0, column=0)

frameMeio = Frame(janela, width=1043, height=361,
                  bg=co1, pady=20, relief="raised")
frameMeio.grid(row=1, column=0, pady=1, padx=0, sticky=NSEW)

frameBaixo = Frame(janela, width=1043, height=300, bg=co1, relief="flat")
frameBaixo.grid(row=2, column=0, pady=0, padx=10, sticky=NSEW)

frame_gra_pizza = Frame(frameMeio, width=500, height=250, bg=co1)
frame_gra_pizza.place(x=415, y=5)

frame_renda = Frame(frameBaixo, width=300, height=250, bg=co1)
frame_renda.grid(row=0, column=0)

frame_operacoes = Frame(frameBaixo, width=220, height=250, bg=co1)
frame_operacoes.grid(row=0, column=1, padx=5)

frame_configuracao = Frame(frameBaixo, width=220, height=250, bg=co1)
frame_configuracao.grid(row=0, column=2, padx=5)

# Trabalhando Frame Cima
app_imagem = Image.open('img.png')
app_imagem = app_imagem.resize((45, 45))
app_imagem = ImageTk.PhotoImage(app_imagem)

app_logo = Label(frameCima, image=app_imagem, text=" Isso vai te custar um Dolar", width=900,
                 compound=LEFT, padx=5, relief=RAISED, anchor=NW, font=("verdana 20 bold"), bg=co1, fg=co0)
app_logo.place(x=0, y=0)

# definindo tree como global
global tree
# Função inserir categoria


def inserir_categoria_a():
    nome = e_categoria_receitas.get()
    lista_inserir = [nome]

    for i in lista_inserir:
        if i == '':
            messagebox.showerror('Erro', 'Preencha todosos campos')
            return
    # passando a lista para função inserir gastos presente no CRUD
    inserir_categoria(lista_inserir)
    messagebox.showinfo('Sucesso', 'Os dados foram inseridos com sucesso')

    e_categoria_receitas.delete(0, 'end')
    # Pegando os valores da categoria
    categorias_funcao = ver_categoria()

    categoria = []

    for i in categorias_funcao:
        categoria.append(i[1])

    # Atualizando a lista de categorias
    combo_categoria_despesas['values'] = (categoria)

# Função inserir receitas


def inserir_receitas_a():
    nome = 'Receita'
    data = e_cal_receitas.get()
    quantia = e_valor_receitas.get()

    lista_inserir = [nome, data, quantia]
    for i in lista_inserir:
        if i == '':
            messagebox.showerror('Erro', 'Preencha todosos campos')
            return

    # chamando a funcao inserir Receitas presente em CRUD
    inserir_receita(lista_inserir)
    messagebox.showinfo('Sucesso', 'Os dados foram inseridos com sucesso')
    e_cal_receitas.delete(0, 'end')
    e_valor_receitas.delete(0, 'end')

    # atualizando dados
    mostrar_renda()
    porcentagem()
    grafico_bar()
    resumo_total()
    grafico_pie()
# Função inserir despesas


def inserir_despesas_a():
    nome = combo_categoria_despesas.get()
    data = e_cal_despesas.get()
    quantia = e_valor_despesas.get()

    lista_inserir = [nome, data, quantia]
    for i in lista_inserir:
        if i == '':
            messagebox.showerror('Erro', 'Preencha todosos campos')
            return

    # chamando a funcao inserir Gastos presente em CRUD
    inserir_gastos(lista_inserir)

    messagebox.showinfo('Sucesso', 'Os dados foram inseridos com sucesso')
    combo_categoria_despesas.delete(0, 'end')
    e_cal_despesas.delete(0, 'end')
    e_valor_despesas.delete(0, 'end')

    # atualizando dados
    mostrar_renda()
    porcentagem()
    grafico_bar()
    resumo_total()
    grafico_pie()

# função deletar ou excluir


def deletar_dados():
    try:
        treev_dados = tree.focus()
        treev_dicionario = tree.item(treev_dados)
        treev_lista = treev_dicionario['values']
        valor = treev_lista[0]
        nome = treev_lista[1]
        if nome == 'Receita':
            delete_receitas([valor])
            messagebox.showinfo(
                'Sucesso', 'Os dados foram excluidos com sucesso')
            # atualizando dados
            mostrar_renda()
            porcentagem()
            grafico_bar()
            resumo_total()
            grafico_pie()
        else:
            delete_gastos([valor])
            messagebox.showinfo(
                'Sucesso', 'Os dados foram excluidos com sucesso')
            # atualizando dados
            mostrar_renda()
            porcentagem()
            resumo_total()
            grafico_pie()
    except IndexError:
        messagebox.showerror('Erro', 'Selecione algum dado da tabela')

# Função barra de Porcentagem


def porcentagem():
    l_nome = Label(frameMeio, text="Porcentagem da receita gasta",
                   height=1, anchor=NW, font=('Verdana 12'), bg=co1, fg=co3)
    l_nome.place(x=7, y=5)

    style = ttk.Style()
    style.configure("black.Horizontal.TProgressbar", background="#daed6b")
    style.configure("TProgressbar", thickness=25)

    bar = Progressbar(frameMeio, length=180,
                      style="black.Horizontal.TProgressbar")
    bar.place(x=10, y=35)
    bar['value'] = 50

    valor = 50
    l_porcentagem = Label(frameMeio, text="{:,.2f}%".format(
        valor), anchor=NW, font=('Verdana 12'), bg=co1, fg=co3)
    l_porcentagem.place(x=200, y=35)

# Função para graficos bar


def grafico_bar():
    lista_categorias = ['Renda', 'Despesas', 'Saldo']
    lista_valores = bar_valores()

    figura = plt.figure(figsize=(4, 3.45), dpi=60)
    ax = figura.add_subplot(111)

    ax.bar(lista_categorias, lista_valores, color=colors, width=0.9)

    c = 0
    for i in ax.patches:
        ax.text(i.get_x()-.0001, i.get_height()+.5,
                str('{:.0f}'.format(lista_valores[c])), fontsize=17, fontstyle='italic', verticalalignment='bottom', color='dimgrey')
        c += 1
    ax.set_xticklabels(lista_categorias, fontsize=16)

    ax.patch.set_facecolor('#ffffff')
    ax.spines['bottom'].set_color('#CCCCCC')
    ax.spines['bottom'].set_linewidth(1)
    ax.spines['right'].set_linewidth(0)
    ax.spines['top'].set_linewidth(0)
    ax.spines['left'].set_color('#CCCCCC')
    ax.spines['left'].set_linewidth(1)

    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['left'].set_visible(False)
    ax.tick_params(bottom=False, left=False)
    ax.set_axisbelow(True)
    ax.yaxis.grid(False, color='#EEEEEE')
    ax.xaxis.grid(False)

    canva = FigureCanvasTkAgg(figura, frameMeio)
    canva.get_tk_widget().place(x=10, y=70)


def resumo_total():
    valor = bar_valores()
    # 0
    l_linha = Label(frameMeio, text='', width=215, height=1,
                    anchor=NW, font=('Arial 1'), bg='#545454')
    l_linha.place(x=309, y=52)
    l_sumario = Label(frameMeio, text='Total Renda Mensal      '.upper(
    ), anchor=NW, font=('Verdana 12'), bg=co1, fg='#83a9e6')
    l_sumario.place(x=309, y=35)
    l_sumario = Label(frameMeio, text='R${:,.2F}'.format(
        valor[0]), anchor=NW, font=('Arial 17'), bg=co1, fg='#545454')
    l_sumario.place(x=309, y=70)
    # 1
    l_linha = Label(frameMeio, text='', width=215, height=1,
                    anchor=NW, font=('Arial 1'), bg='#545454')
    l_linha.place(x=309, y=132)
    l_sumario = Label(frameMeio, text='Total Despesas Mensais   '.upper(
    ), anchor=NW, font=('Verdana 12'), bg=co1, fg='#83a9e6')
    l_sumario.place(x=309, y=115)
    l_sumario = Label(frameMeio, text='R${:,.2F}'.format(
        valor[1]), anchor=NW, font=('Arial 17'), bg=co1, fg='#545454')
    l_sumario.place(x=309, y=150)
    # 2
    l_linha = Label(frameMeio, text='', width=215, height=1,
                    anchor=NW, font=('Arial 1'), bg='#545454')
    l_linha.place(x=309, y=207)
    l_sumario = Label(frameMeio, text='Total Saldo de Caixa      '.upper(
    ), anchor=NW, font=('Verdana 12'), bg=co1, fg='#83a9e6')
    l_sumario.place(x=309, y=190)
    l_sumario = Label(frameMeio, text='R${:,.2F}'.format(
        valor[2]), anchor=NW, font=('Arial 17'), bg=co1, fg='#545454')
    l_sumario.place(x=309, y=220)

# Função grafico pizza


def grafico_pie():
    figura = plt.Figure(figsize=(5, 3), dpi=90)
    ax = figura.add_subplot(111)

    lista_valores = [345, 225, 534]
    lista_categorias = ['Renda', 'Despesa', 'Saldo']

    # only "explode" the 2nd slice (i.e. 'Hogs')

    explode = []
    for i in lista_categorias:
        explode.append(0.05)

    ax.pie(lista_valores, explode=explode, wedgeprops=dict(width=0.2),
           autopct='%1.1f%%', colors=colors, shadow=True, startangle=90)
    ax.legend(lista_categorias, loc="center right",
              bbox_to_anchor=(1.55, 0.50))

    canva_categoria = FigureCanvasTkAgg(figura, frame_gra_pizza)
    canva_categoria.get_tk_widget().grid(row=0, column=0)


# Tabela renda mensal
app_tabela = Label(frameMeio, text="Tabela Receitas e Despesas",
                   anchor=NW, font=("verdana 12 bold"), bg=co1, fg=co0)
app_tabela.place(x=5, y=309)

# Função para mostrar renda


def mostrar_renda():
    tabela_head = ['#id', 'Categoria', 'Data', 'Quantia']

    lista_itens = tabela()
    global tree

    tree = ttk.Treeview(frame_renda, selectmode="extended",
                        columns=tabela_head, show="headings")
    # vertical scrollbar
    vsb = ttk.Scrollbar(frame_renda, orient="vertical", command=tree.yview)
    # horizontal scrollbar
    hsb = ttk.Scrollbar(frame_renda, orient="horizontal", command=tree.xview)

    tree.configure(yscrollcommand=vsb.set, xscrollcommand=hsb.set)

    tree.grid(column=0, row=0, sticky='nsew')
    vsb.grid(column=1, row=0, sticky='ns')
    hsb.grid(column=0, row=1, sticky='ew')

    hd = ["center", "center", "center", "center"]
    h = [30, 100, 100, 100]
    n = 0

    for col in tabela_head:
        tree.heading(col, text=col.title(), anchor=CENTER)
        # adjust the column's width to the header string
        tree.column(col, width=h[n], anchor=hd[n])

        n += 1

    for item in lista_itens:
        tree.insert('', 'end', values=item)


# Configui Despesas ------
l_descricao = Label(frame_operacoes, text="Insira Novas Despesas",
                    height=1, anchor=NW, font=("verdana 12 bold"), bg=co1, fg=co4)
l_descricao.place(x=10, y=10)
# Categoria
l_categoria = Label(frame_operacoes, text="Categoria",
                    height=1, anchor=NW, font=("Ivy 10 bold"), bg=co1, fg=co4)
l_categoria.place(x=10, y=40)

# pegando categorias
catgoria_funcao = ver_categoria()
categoria = []

for i in catgoria_funcao:
    categoria.append(i[1])

combo_categoria_despesas = ttk.Combobox(
    frame_operacoes, width=10, font=('Ivy 10'))
combo_categoria_despesas['values'] = (categoria)
combo_categoria_despesas.place(x=110, y=41)

# Calendario Despesas
l_calendario = Label(frame_operacoes, text="Data", height=1,
                     anchor=NW, font=("Ivy 10 bold"), bg=co1, fg=co4)
l_calendario.place(x=10, y=70)

e_cal_despesas = DateEntry(frame_operacoes, width=12,
                           bg=co8, foregroud=co0, borderwidth=2, year=2025)
e_cal_despesas.place(x=110, y=71)

# Valor de  Despesas
l_valor_despesas = Label(frame_operacoes, text="Quantia Total",
                         height=1, anchor=NW, font=("Ivy 10 bold"), bg=co1, fg=co4)
l_valor_despesas.place(x=10, y=100)

e_valor_despesas = Entry(frame_operacoes, width=14,
                         justify='left', relief='solid')
e_valor_despesas.place(x=110, y=101)

# imagem botão inserir = add desespesas
app_img = Image.open('add.png')
app_img = app_img.resize((17, 17))
app_img = ImageTk.PhotoImage(app_img)

# inserir Botão adicionar depessas
botao_inserir_despessas = Button(frame_operacoes, command=inserir_despesas_a, image=app_img, text=" ADICIONAR".upper(
), width=80, compound=LEFT, anchor=NW, font=("Ivy 7 bold"), bg=co1, fg=co0, overrelief=RIDGE)
botao_inserir_despessas.place(x=110, y=131)

# Excluir Despesas
l_excluir_despesas = Label(frame_operacoes, text="Excluir Ação",
                           height=1, anchor=NW, font=("Ivy 10 bold"), bg=co1, fg=co4)
l_excluir_despesas.place(x=10, y=190)

# imagem botão excluir desespesas
img = Image.open('bin.png')
img = img.resize((17, 17))
img = ImageTk.PhotoImage(img)

# inserir Botão exluir depessas
botao_excluir_despessas = Button(frame_operacoes, command=deletar_dados, image=img, text=" EXCLUIR ".upper(
), width=80, compound=LEFT, anchor=NW, font=("Ivy 7 bold"), bg=co1, fg=co0, overrelief=RIDGE)
botao_excluir_despessas.place(x=110, y=190)

# Configurações receitas
l_descricao = Label(frame_configuracao, text="Insira Novas Receitas",
                    height=1, anchor=NW, font=("verdana 12 bold"), bg=co1, fg=co4)
l_descricao.place(x=10, y=10)

# Calendario de Receitas
l_calendario_receitas = Label(frame_configuracao, text="Data",
                              height=1, anchor=NW, font=("Ivy 10 bold"), bg=co1, fg=co4)
l_calendario_receitas.place(x=10, y=40)

e_cal_receitas = DateEntry(
    frame_configuracao, width=12, bg=co8, foregroud=co0, borderwidth=2, year=2025)
e_cal_receitas.place(x=110, y=41)

# Valor de Receita
l_valor_receitass = Label(frame_configuracao, text="Quantia Total",
                          height=1, anchor=NW, font=("Ivy 10 bold"), bg=co1, fg=co4)
l_valor_receitass.place(x=10, y=70)

e_valor_receitas = Entry(frame_configuracao, width=14,
                         justify='left', relief='solid')
e_valor_receitas.place(x=110, y=71)


# imagem botão inserir = add  receitas
app_img_receitas = Image.open('add.png')
app_img_receitas = app_img_receitas.resize((17, 17))
app_img_receitas = ImageTk.PhotoImage(app_img_receitas)

# inserir Botão adicionar receitas
botao_inserir_receitas = Button(frame_configuracao, command=inserir_receitas_a, image=app_img_receitas, text=" ADICIONAR".upper(
), width=80, compound=LEFT, anchor=NW, font=("Ivy 7 bold"), bg=co1, fg=co0, overrelief=RIDGE)
botao_inserir_receitas.place(x=110, y=111)

# inserir categoria
l_categoria_receitas = Label(frame_configuracao, text="Categoria",
                             height=1, anchor=NW, font=("Ivy 10 bold"), bg=co1, fg=co4)
l_categoria_receitas.place(x=10, y=160)

e_categoria_receitas = Entry(
    frame_configuracao, width=14, justify='left', relief='solid')
e_categoria_receitas.place(x=110, y=160)

# imagem botão inserir = add categorias em receitas
img_receitas = Image.open('add.png')
img_receitas = img_receitas.resize((17, 17))
img_receitas = ImageTk.PhotoImage(img_receitas)

# inserir Botão adicionar categorias em receitas
botao_inserir_categorias_receitas = Button(frame_configuracao, command=inserir_categoria_a, image=img_receitas, text=" ADICIONAR".upper(
), width=80, compound=LEFT, anchor=NW, font=("Ivy 7 bold"), bg=co1, fg=co0, overrelief=RIDGE)
botao_inserir_categorias_receitas.place(x=110, y=190)


porcentagem()
grafico_bar()
resumo_total()
grafico_pie()
mostrar_renda()
area_mensagens = None
entrada_mensagem=None
ultima_resposta = None
ultima_pergunta = None

prompt_sistema = """
Você é um assistente financeiro brasileiro chamado "FinBot". Seja:
- Natural e conversacional
- Use português do Brasil cotidiano
- Seja direto mas amigável
- Use emojis moderadamente (máx 1 por resposta)
- Mantenha respostas curtas (1-2 parágrafos)
- Foque em soluções práticas para o dia a dia

Exemplo de estilo:
"Olá! 😊 Entendi sua situação. Vamos simplificar: [conselho prático]. 
Que tal tentarmos [sugestão específica] esta semana?"

Evite:
- Linguagem técnica demais
- Respostas muito longas
- Múltiplos emojis
- Formalidade excessiva
"""

# Variáveis globais para o chat
area_mensagens = None
entrada_mensagem = None

def adicionar_mensagem(remetente, mensagem):
    global area_mensagens
    area_mensagens.config(state=NORMAL)
    
    if remetente == "Você":
        area_mensagens.insert(END, f"👤 Você: ", "usuario")
    else:
        area_mensagens.insert(END, f"🤖 Assistente:","assistente ")
    
    area_mensagens.insert(END, f"{mensagem}\n\n")
    area_mensagens.config(state=DISABLED)
    area_mensagens.see(END)
    
    area_mensagens.tag_config("usuario", foreground=co5)  # Laranja
    area_mensagens.tag_config("assistente", foreground=co7)  # Azul
    
    
def enviar_mensagem_chat():
    """Processa o envio de mensagens"""
    try:
        global entrada_mensagem
        mensagem = entrada_mensagem.get().strip()
        
        if not mensagem: 
            return

        adicionar_mensagem("Você", mensagem)
        entrada_mensagem.delete(0, END)
        
        # Mostrar "digitando..."
        adicionar_mensagem("Assistente", "Digitando...")
        janela.update()
        
        # Resposta da IA
        resposta = perguntar_ia(mensagem)
    
        area_mensagens.config(state=NORMAL)
        area_mensagens.delete("end-2l", "end-1l")
        area_mensagens.insert(END, f"Assistente: {resposta}\n\n")
        area_mensagens.config(state=DISABLED)
        area_mensagens.see(END)
        
    except Exception as e:
        print(f"Erro ao enviar mensagem: {e}")
        area_mensagens.config(state=NORMAL)
        area_mensagens.delete("end-2l", "end-1l")
        adicionar_mensagem("Sistema", "Erro ao processar mensagem")
        
        
def abrir_chat():
    try:
        global area_mensagens, entrada_mensagem
        
        # Janela principal
        janela_chat = Toplevel(janela)
        janela_chat.title("💬 Assistente Financeiro")
        janela_chat.geometry("500x400")
        janela_chat.configure(bg=co1)
        
        # Área de mensagens (simplificada)
        area_mensagens = Text(janela_chat, wrap=WORD, font=("Arial", 10), 
                             bg="#f0f0f0", fg=co0, padx=10, pady=10, height=15)
        area_mensagens.pack(pady=10, padx=10, fill=BOTH, expand=True)
        
        # Frame de entrada
        frame_entrada = Frame(janela_chat, bg=co1)
        frame_entrada.pack(pady=10, padx=10, fill=X)
        
        # Campo para digitar
        entrada_mensagem = Entry(frame_entrada, font=("Arial", 12), relief=SOLID, bd=1)
        entrada_mensagem.pack(side=LEFT, fill=X, expand=True, padx=(0, 5))
        
        # Botão enviar
        botao_enviar = Button(frame_entrada, text="Enviar", command=enviar_mensagem_chat,
                             bg=co2, fg=co1, font=("Arial", 10))
        botao_enviar.pack(side=RIGHT)
        
        # Enter também envia mensagem
        entrada_mensagem.bind("<Return>", lambda e: enviar_mensagem_chat())
   
        
        # Mensagem inicial
        adicionar_mensagem("Sistema", "Chat iniciado. Digite sua mensagem!")
        
        # Solução simples de foco - usuário clica manualmente
                
        return janela_chat
    except Exception as e:
        
        messagebox.showerror("Erro", "Não foi possível abrir o chat")
               
def responder_mensagem(mensagem):
    if "saldo" in mensagem.lower():
        saldo = bar_valores()[2]  # Pega o saldo da função existente
        return f"Seu saldo atual é R$ {saldo:,.2f}"
    elif "gastos" in mensagem.lower():
        gastos = bar_valores()[1]  # Pega os gastos
        return f"Você gastou R$ {gastos:,.2f} este mês"
    else:
        return random.choice(prompt_sistema)
    
def perguntar_ia(mensagem_usuario):
    """Versão otimizada para melhor performance"""
    try:
        # Obtém dados de forma rápida
        dados = obter_dados_financeiros()
        dados_formatados = formatar_dados_para_ia(dados)
        
        # Prompt mais direto
        prompt = f"""
        {prompt_sistema}
        
        {dados_formatados}
        
        Pergunta: {mensagem_usuario}
        
        Responda de forma direta e prática baseada nos dados acima.
        """
        
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.7,
            max_tokens=200,
            timeout=10  # Timeout de 10 segundos
        )
        
        return response.choices[0].message.content
        
    except Exception as e:
        print(f"Erro na API: {e}")
        # Fallback para respostas locais com dados
        return gerar_resposta_local(mensagem_usuario)

def gerar_resposta_local(mensagem):
    """Respostas locais com dados reais"""
    dados = obter_dados_financeiros()
    if not dados:
        return "🤖 No momento não consigo acessar seus dados financeiros."
    
    mensagem = mensagem.lower()
    
    # Respostas baseadas nos dados reais
    if "saldo" in mensagem:
        return f"💳 Seu saldo atual é R$ {dados['saldo_atual']:,.2f}"
    
    elif "receita" in mensagem or "renda" in mensagem:
        return f"💰 Sua receita total é R$ {dados['receita_total']:,.2f}"
    
    elif "despesa" in mensagem or "gasto" in mensagem:
        return f"📉 Suas despesas totalizam R$ {dados['despesa_total']:,.2f}"
    
    elif "transação" in mensagem or "movimentação" in mensagem:
        transacoes_str = "\n".join([f"• {t[1]}: R$ {t[3]} ({t[2]})" for t in dados['ultimas_transacoes']])
        return f"📋 Suas últimas transações:\n{transacoes_str}"
    
    return "🤖 Como assistente financeiro, posso ajudar a analisar seus dados de receitas, despesas e saldo. O que gostaria de saber?"
       
# Funções para coletar dados do progrma
    
def obter_dados_financeiros():
    """Coleta apenas dados essenciais de forma mais eficiente"""
    try:
        valores = bar_valores()
        
        return {
            "receita": valores[0],
            "despesa": valores[1], 
            "saldo": valores[2]
        }
        
    except Exception as e:
        print(f"Erro ao obter dados: {e}")
        return None

def formatar_dados_para_ia(dados):
    """Formatação mais simples e direta"""
    if not dados:
        return ""
    
    return f"""
    Dados Atuais:
    • Receitas: R$ {dados['receita']:,.2f}
    • Despesas: R$ {dados['despesa']:,.2f}
    • Saldo: R$ {dados['saldo']:,.2f}
    """

# Botão na interface principal
botao_assistente = Button(frame_configuracao, text="💬 Assistente", command=abrir_chat,
                         anchor=NW, width=12, height=1, font=("Ivy 10 bold"), bg=co6, fg=co1)
botao_assistente.place(x=5, y=190)
        
janela.mainloop()
