import openpyxl #biblioteca para manipulação de arquivos Excel
from openpyxl import Workbook #classe Workbook para criar uma nova planilha
import selenium #Selenium para automação de navegador
from selenium.webdriver import Chrome #driver do Chrome para controle do navegador
from selenium.webdriver.common.keys import Keys #importa as teclas do teclado para interagir com elementos
from openpyxl import load_workbook #importa a funçãoload_workbook para carregar um arquivo Excel existente
import pyautogui as p #biblioteca PyAutoGUI para automação de interface gráfica
import rpa as r

wb = Workbook() #cria um novo arquivo excel
nome_arquivo = "meu_arquivo_teste.xlsx" #define o nome do arquivo a ser salvo
wsl = wb.active #obtém a planilha ativa dentro do arquivo excel
wsl.title = 'Planilha Aula' #definindo o titulo da planilha do excel

#salva o arquivo excel no diretorio especificado
wb.save(filename=r'C:\Users\Tales\OneDrive\Desktop\meu_arquivo_teste.xlsx')

#part 02 - coletar elemento de um site informativo de cotacao de dolar
r.init(visual_automation=True, chrome_browser=True)
r.url(r'https://br.investing.com/currencies/usd-brl')
janela = p.getActiveWindow()
janela.maximize()
p.sleep(3)
dolar = r.read('//*[@id="__next"]/div[2]/div[2]/div[2]/div[1]/div[1]/div[3]/div[1]/div[1]/div[1]')
p.sleep(1)
print(dolar)
r.close()
