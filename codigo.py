import pyautogui
import pandas as pd
# Link URL do Hashtag programação para automação

link_URL = 'https://dlp.hashtagtreinamentos.com/python/intensivao/login' 


# Função para abrir o chrome - Passo 1 - abrir o chrome
def abrir_chrome():
    pyautogui.press('win')
    pyautogui.sleep(5)
    pyautogui.write('chrome')
    pyautogui.press('enter')
    pyautogui.sleep(5)
    pyautogui.click(x=1003, y=528)
    pyautogui.sleep(5)
   
# Função para abrir o link e fazer o login - Passo 2 - abrir o link e fazer o login

def login():
    pyautogui.hotkey('ctrl', 'l')
    pyautogui.sleep(5)
    pyautogui.write(link_URL)
    pyautogui.press('enter')
    pyautogui.sleep(5)
    pyautogui.click(x=821, y=374)
    pyautogui.sleep(5)
    pyautogui.write('nicolas@teste.com')
    pyautogui.press('tab')
    pyautogui.write('123456')
    pyautogui.press('enter')
    pyautogui.sleep(7)
    
def abrir_Base_de_dados():
    tabela = pd.read_csv("produtos.csv")


abrir_chrome()
login()
