import datetime
import os
import string
import time

import pyautogui
import pygetwindow
import pyperclip


class RPACorporativo:
    def abrir_notepad(self):
        os.system("notepad")
        time.sleep(3)


    def gerar_relatorio(self, nome, setor):
        janela = pygetwindow.getActiveWindow()
        if janela:
            janela.maximize()
            time.sleep(1)
            pyautogui.hotkey('ctrl', 't')
            time.sleep(2)
            pyautogui.write(nome, interval=0.1)
            time.sleep(1)
            pyautogui.press('enter')
            pyautogui.hotkey('ctrl', 'v')
        else:
            print("Erro: Nao foi possível identificar a janela do Notepad.")

    def salvar_relatorio(self):
        pyautogui.hotkey('ctrl', 's')
        time.sleep(2)
        print(datetime.datetime.now())
        pyautogui.press('enter')

    def registrar_excel(self, nome, setor):
        os.system('start chrome')
        time.sleep(2)
        pyautogui.write('sheets.google.com', interval=0.1)
        pyautogui.press('enter')
        time.sleep(5)
        pyautogui.moveTo(138, 366, duration=1.0)
        pyautogui.click()
        time.sleep(2)
        pyautogui.write('oi',interval=0.1)
        time.sleep(1)
        pyautogui.press('tab')
        pyautogui.press('enter')
        pyautogui.write('tudo bem?', interval=0.1)
        # while True:
        #     print(pyautogui.position())
        #     time.sleep(1)



    def gerar_documento_word(self):
        pyautogui.hotkey('ctrl', 't')
        pyautogui.write('docs.google.com', interval=0.1)
        pyautogui.press('enter')
        time.sleep(2)
        pyautogui.moveTo(40, 366, duration=1.0)
        pyautogui.click()
        time.sleep(3)
        pyautogui.write('oiiii', interval=0.1)
        time.sleep(1)



    def fechar_programas(self):
        pyautogui.hotkey('alt', 'f4')
        pyautogui.press('enter')

rpa = RPACorporativo()
nome = input('Informe o nome do operador: ')
setor = input('Informe o setor: ')
pyperclip.copy(setor)
print(datetime.datetime.now())
rpa.abrir_notepad()
rpa.gerar_relatorio(nome, setor)
rpa.salvar_relatorio()
rpa.registrar_excel(nome, setor)
rpa.gerar_documento_word()
rpa.fechar_programas()