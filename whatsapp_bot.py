import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Lista de contatos
contatos = ["Kamille Xavier", "Mãe", "Papai", "Emilly"]

# Mensagem que será enviada
mensagem = "Olá, estou criando uma automação e essa é uma mensagem automática para teste, por favor, desconsidere."

# Iniciar navegador
service = Service(ChromeDriverManager().install())
nav = webdriver.Chrome(service=service)
nav.get("https://web.whatsapp.com")

# Esperar login
print(" Escaneie o QR code para entrar no WhatsApp Web...")
WebDriverWait(nav, 300).until(
    EC.presence_of_element_located((By.XPATH, '//div[@id="side"]'))
)


# Função para enviar mensagem para um contato
def enviar_mensagem(contato, texto):
    
    # Encontrar e clicar na barra de pesquisa
    search_box = WebDriverWait(nav, 10).until(
        EC.presence_of_element_located((By.XPATH, '//div[@contenteditable="true"][@data-tab="3"]'))
    )
    search_box.clear()
    search_box.send_keys(contato)
    time.sleep(1)  # Pequena pausa para o WhatsApp carregar o resultado
    search_box.send_keys(Keys.ENTER)

    # Caixa de mensagem
    msg_box = WebDriverWait(nav, 10).until(
        EC.presence_of_element_located((By.XPATH, '//div[@contenteditable="true"][@data-tab="10"]'))
    )
    msg_box.send_keys(texto)
    msg_box.send_keys(Keys.ENTER)
    print(f" Mensagem enviada para {contato}")

# Enviar para todos os contatos da lista
for contato in contatos:
    enviar_mensagem(contato, mensagem)
    time.sleep(1)  # Pausa entre os envios para evitar erros

print(" Todas as mensagens foram enviadas com sucesso!")