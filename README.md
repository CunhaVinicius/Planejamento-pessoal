Esse projeto de Orçamento Pessoal que estou criando com base nos videos do canal do youtube (Pybeginners | João) tambem fiz algumas alteraçôes e integrei um assistente com a IA (GROQ)

Passo a passo completo para instalar e usar o projeto:

# Clone o repositório
git clone https://github.com/CunhaVinicius/Planejamento-pessoal.git

# Entre na pasta do projeto
cd Planejamento-pessoal

# Instale as dependências
pip install -r requirements.txt

# Configure suas chaves de API (opcional) Site para criar sua KEY_API (https://console.groq.com/home)
# Renomeie o arquivo config.exemplo.py para config.py
# E preencha com suas chaves API se quiser usar a IA

# Execute o programa
python main.py

SE TIVER PROBLEMAS COM DEPENDÊNCIAS:
# Instalação alternativa se houver erros
pip install tkcalendar pillow matplotlib requests groq python-dotenv

PRIMEIRO USO
# Primeiro uso: O programa criará automaticamente o banco de dados
# Sem API: Funciona mesmo sem chaves de API (usando respostas locais)
# Personalização: Edite config.py para ajustar o comportamento

# Se der erro de permissão no Windows
python -m pip install -r requirements.txt
