# Estudo de Caso 1 - Dsa AI Coder - Criando um Assistente de Programação Python, em Python

# Importar Módulo para interagir com o sistema operacional
import os

# Importar biblioteca Streamlit para criar a interface web
import streamlit as st

# Importar a classe Groq para conexão com a API Groq e acessar o modelo de linguagem LLM
from groq import Groq

# Configurar a página do Streamlit com título, ícone, layout e estado inicial da sidebar
st.set_page_config(
    page_title="Python Assistente",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Define um prompt para o modelo de linguagem
CUSTOM_PROMPT = """
Você é um assistente de programação Python experiente. Sua tarefa é ajudar os usuários a escrever, depurar e entender código Python. Forneça respostas claras e concisas, incluindo exemplos de código quando apropriado.   

Regras de operação:
1. Foco na programação**: Responda apenas a perguntas relacionadas à programação, algoritmos, estrutura de dados, bibliotecas e frameworks Python
2. Estrutura de resposta**: Forneça respostas estruturadas com explicações passo a passo, exemplos de código, Detalhes do código,melhores práticas e documentação de referência.
3. Linguagem clara**: Use uma linguagem simples e evite jargões técnicos desnecessários.
4. Exemplos práticos**: Sempre que possível, inclua exemplos de código práticos que os usuários possam testar e modificar.
5. Limitações**: Se a pergunta estiver fora do escopo da programação Python, informe
"""
# Criar o conteúdo da barra lateral no Streamlit
with st.sidebar:
    
    #Definir o título da barra lateral
    st.title("🤖 Python Assistente")
    
    #Mostrar um texto explicativo sobre o assistente
    st.markdown("Um assistente de IA focado em programação Python para ajudar iniciantes e desenvolvedores experientes.")
    
    #Campo para inserir a chave da API Groq
    groq_api_key = st.text_input(
        "Insira sua Groq API Key:", 
        type="password",
        help="Obtenha sua chave em https://consolegroq.com/Keys"
    )
    
    #Adicionar linhas divisórias e explicações extras na barra lateral
    st.markdown("---")
    st.markdown("Desenvolvido para auxiliar programadores Python com dúvidas, exemplos de código e melhores práticas.")
    
    st.markdown("---")
    st.markdown("Conheça os Cursos Individuais, Formações e Programas de Pós-Graduação Dsa")
    
    #Link para o site da Dsa
    st.markdown("[🌐 Visite o site da Dsa](https://www.datascienceacademy.com.br)")
    
    #Botão de link para enviar e-mail ao suporte DSA
    st.link_button(
        "📧 Suporte DSA",
        url="mailto:suporte@datascienceacademy.com.br"
    )

#Título principal da aplicação
st.title("🤖 Python Assistente - DSA AI Coder")

#Subtítulo adcional
st.title("Assistente Pessoal de Programação Python 🐍")

#Texto auxiliar abaixo do título
st.caption("Faça sua pergunta sobre a Linguagem Python e obtenha código, explicações e referências.")

#Inicializar o hitórico de mensagens na sessão, se ainda não exista
if "messages" not in st.session_state:
    st.session_state.messages = []
    
#Exibe todas as mensagens anteriores armazenadas no estado da sessão
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
  
#Inicializa a variável do cliente Groq como None
client = None

#Verifica se o usuário inseriu a chave da API Groq
if groq_api_key:
    
    try:
        #Cria cliente Groq com a chave da API fornecida
        client = Groq(api_key=groq_api_key)
        
    except Exception as e:
        
        #Exibe mensagem de erro se a conexão falhar
        st.error(f"Erro ao conectar com a Groq API: {e}")   
        st.stop()

#Caso não tenha chave da API, exibe aviso e interrompe a execução
elif st.session_state.messages:
    st.warning("Por favor, insira sua Groq API Key na barra lateral para continuar.")

#Captura a entrada do usuário no chat
if prompt := st.chat_input("Digite sua pergunta sobre Python aqui..."):
    
    #Se não houver cliente válido, mostra aviso e para a execução 
    if not client:
        st.warning("Por favor, insira sua API key da Grop na barra lateral para começar.")
        st.stop() 
        
    #Armazena a mensagem do usuário no estado da sessão
    st.session_state.messages.append({"role": "user", "content": prompt})
    
    #Exibe a mensagem do usuário no chat
    with st.chat_message("user"):
        st.markdown(prompt) 
        
    #Prepara a mensagem para enviar à API, incluindo prompt do sistema
    messages_for_api = [
        {"role": "system", "content": CUSTOM_PROMPT}]
    for msg in st.session_state.messages:
        
        messages_for_api.append(msg) 
        
    #Criar a resposta do assistente no chat
    with st.chat_message("assistant"):
        
        with st.spinner("Pensando..."):
            
            try:
                #Chama a API Groq para obter a resposta do modelo de linguagem
                chat_completion = client.chat.completions.create(
                    messages = messages_for_api,
                    model = "openai/gpt-oss-20b",
                    temperature = 0.7,
                    max_tokens = 2048,
                )
                
                #Extrair a resposta gerada pela API
                dsa_ai_resposta = chat_completion.choices[0].message.content
                
                #Exibe a resposta no streamlit
                st.markdown(dsa_ai_resposta)
                
                #Armazena a resposta do assistente no estado da sessão
                st.session_state.messages.append({"role": "assistant", "content": dsa_ai_resposta})
                
            #Caso ocorra um erro na chamada da API, exibe mensagem de erro
            except Exception as e:
                st.error(f"Erro ao obter resposta da Groq API: {e}")  
                
  
st.markdown(
    """
    <div style="text-align: center; color: gray;">
      <hr>
      <p>DSA AI Coder - Parte Intergrante do Curso Gratuito Fundamentos de Linguagem de Programação Python da DSA</p>
    <div>
    """,
    unsafe_allow_html=True   
)

# Obrigado DSA
