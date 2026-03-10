import openpyxl  # Manipulação de arquivos Excel
from openpyxl import Workbook  # Criar uma nova planilha
import selenium  # Selenium para automação de navegador
from selenium import webdriver  # WebDriver do Selenium
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.keys import Keys  # Teclas do teclado
from selenium.webdriver.common.by import By  # Para localizar elementos
from selenium.webdriver.support.ui import Select
from openpyxl import load_workbook  # Carregar um arquivo Excel existente
import datetime as dt  # Manipulação de datas
from openpyxl.styles import PatternFill  # Formatação de cores no Excel
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def pegar_preco_steam(navegador, wait):

    navegador.get("https://store.steampowered.com/app/1771300/Kingdom_Come_Deliverance_II/")

    Select(navegador.find_element(By.ID, "ageDay")).select_by_value('8')
    Select(navegador.find_element(By.ID, "ageMonth")).select_by_value('August')
    Select(navegador.find_element(By.ID, "ageYear")).select_by_value('2003')

    navegador.find_element(By.ID, "view_product_page_btn").click()

    try:
        preco = wait.until(
            EC.presence_of_element_located((By.CLASS_NAME, "game_purchase_price"))
        ).text
    except:
        preco = "Erro"

    return preco

def pegar_preco_epic(navegador, wait):

    navegador.get('https://store.epicgames.com/pt-BR/p/kingdom-come-deliverance-2-664783')

    wait.until(EC.presence_of_element_located((By.ID, "day_toggle"))).click()
    wait.until(EC.element_to_be_clickable((By.XPATH, "//*[@id='day_menu']/li[9]/button/div/div[1]/span/span"))).click()

    wait.until(EC.presence_of_element_located((By.ID, "month_toggle"))).click()
    wait.until(EC.element_to_be_clickable((By.XPATH, "//*[@id='month_menu']/li[9]/button/div/div[1]/span/span"))).click()

    wait.until(EC.presence_of_element_located((By.ID, "year_toggle"))).click()
    wait.until(EC.element_to_be_clickable((By.XPATH, "//*[@id='year_menu']/li[25]/button/div/div[1]/span/span"))).click()

    navegador.find_element(By.ID, "btn_age_continue").click()

    try:
        preco = wait.until(
            EC.presence_of_element_located((By.XPATH, "//aside//span/strong"))
        ).text
    except:
        preco = "Erro"

    return preco

def pegar_preco_gog(navegador, wait):

    navegador.get('https://www.gog.com/en/game/kingdom_come_deliverance_ii_royal_edition')

    try:
        preco = wait.until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, '[selenium-id="ProductFinalPrice"]'))
        ).text
    except:
        preco = "Erro"

    return preco

def salvar_excel(precoSteam,precoEpic,precoGog):

    wb = Workbook()
    ws = wb.active
    ws.title = "Preços"

    hoje = dt.date.today().strftime('%d/%m/%Y')

    ws["B10"] = f"Steam {hoje}"
    ws["B11"] = precoSteam

    ws["D10"] = f"Epic {hoje}"
    ws["D11"] = precoEpic

    ws["F10"] = f"GOG {hoje}"
    ws["F11"] = precoGog

    cor = PatternFill("solid", fgColor="00FFFA00")

    ws["B11"].fill = cor
    ws["D11"].fill = cor
    ws["F11"].fill = cor

    wb.save(r"C:\Users\Tales\OneDrive\Desktop\precos_kingcome_delivarence_2.xlsx")

def main():

    service = Service(ChromeDriverManager().install())
    navegador = webdriver.Chrome(service=service)
    navegador.maximize_window()

    wait = WebDriverWait(navegador, 10)

    try:
        print("Buscando preço na Steam...")
        precoSteam = pegar_preco_steam(navegador, wait)

        print("Buscando preço na Epic...")
        precoEpic = pegar_preco_epic(navegador, wait)

        print("Buscando preço na GOG...")
        precoGog = pegar_preco_gog(navegador, wait)
    finally:
        navegador.quit()

    salvar_excel(precoSteam, precoEpic, precoGog)

    print("Pesquisa concluída!")

if __name__ == "__main__":
    main()