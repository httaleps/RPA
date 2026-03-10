import openpyxl  # Manipulação de arquivos Excel
from openpyxl import Workbook  # Criar uma nova planilha
import selenium  # Selenium para automação de navegador
from selenium import webdriver  # WebDriver do Selenium
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.keys import Keys  # Teclas do teclado
from selenium.webdriver.common.by import By  # Para localizar elementos
from openpyxl import load_workbook  # Carregar um arquivo Excel existente
import pyautogui as p  # Automação de interface gráfica
import rpa as r  # Automação RPA
import datetime as dt  # Manipulação de datas
from openpyxl.styles import PatternFill  # Formatação de cores no Excel



# Criação do arquivo Excel
wb = Workbook()
nome_arquivo = "meu_arquivo_teste.xlsx"
wsl = wb.active
wsl.title = 'Planilha Aula com Selenium'

# Salvar o arquivo na área de trabalho (modifique o caminho se necessário)
caminho_arquivo = r'C:\Users\Tales\OneDrive\Desktop\meu_arquivo_teste_Com_Selenium.xlsx'
wb.save(filename=caminho_arquivo)

#iniciar o navegador com o ChromeDriver
service = Service(ChromeDriverManager().install())
navegador = webdriver.Chrome(service=service)

#Acessar a página de cotação do dólar
navegador.get('https://br.investing.com/currencies/usd-brl')
p.sleep(2)
navegador.maximize_window()
p.sleep(2)

# Extrair a cotação do dólar (atualize o XPATH conforme necessário)
try:
    dolar = navegador.find_element(
        By.XPATH, '//*[@id="__next"]/div[2]/div[2]/div[2]/div[1]/div[1]/div[3]/div[1]/div[1]/div[1]').text
    print(f"Cotação do dólar encontrada: {dolar}")
except Exception as e:
    print("Erro ao encontrar a cotação do dólar:", e)
    dolar = "Erro"

# Fechar o navegador
navegador.quit()

# Preencher os dados na planilha
wsl['A9'] = "A cotação do dólar hoje, %s, é: " % dt.date.today().strftime('%d/%m/%Y')
wsl['B10'] = dolar

# Aplicar cor de destaque na célula da cotação
wsl['B10'].fill = PatternFill("solid", fgColor="00FFFA00")

# Salvar o arquivo atualizado
wb.save(filename=caminho_arquivo)

print("Cotação salva no arquivo Excel com sucesso!")