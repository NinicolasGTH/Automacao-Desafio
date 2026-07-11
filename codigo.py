import pyautogui
import pandas as pd
# Link URL do Hashtag programação para automação

link_URL = 'https://dlp.hashtagtreinamentos.com/python/intensivao/login' 


# Função para abrir o chrome - Passo 1 - abrir o chrome
def abrir_chrome():
    pyautogui.press('win')
    pyautogui.sleep(8)
    pyautogui.write('chrome')
    pyautogui.press('enter')
    pyautogui.sleep(5)
    pyautogui.click(x=1003, y=528)
    pyautogui.sleep(8)
   
# Função para abrir o link e fazer o login - Passo 2 - abrir o link e fazer o login

def login():
    pyautogui.hotkey('ctrl', 'l')
    pyautogui.sleep(8)
    pyautogui.write(link_URL)
    pyautogui.press('enter')
    pyautogui.sleep(8)
    pyautogui.click(x=821, y=374)
    pyautogui.sleep(8)
    pyautogui.write('nicolas@teste.com')
    pyautogui.press('tab')
    pyautogui.write('123456')
    
    pyautogui.press('enter')
    pyautogui.sleep(8)
    
    
def abrir_Base_de_dados():
    tabela = pd.read_csv("produtos.csv")
    print(tabela)    
    for linha in tabela.index:
        # passo 3: cadastrar o produto
        pyautogui.click(x=961, y=257) #clicar no campo de código
        codigo = tabela.loc[linha, "codigo"]
        pyautogui.write(codigo)
        pyautogui.press('tab')
        
        
        # marca
        marca = tabela.loc[linha, "marca"]
        pyautogui.write(marca)
        pyautogui.press('tab')
        
        # tipo
        tipo = tabela.loc[linha, "tipo"]   
        pyautogui.write(tipo)
        pyautogui.press('tab')
        
        # categoria        
        categoria = tabela.loc[linha, "categoria"]
        pyautogui.write(str(categoria))
        pyautogui.press("tab")
        
        # preco
        preco = tabela.loc[linha, "preco_unitario"]
        pyautogui.write(str(preco))
        pyautogui.press("tab")
        
        # custo
        custo = tabela.loc[linha, "custo"]
        pyautogui.write(str(custo))
        pyautogui.press('tab')
            
        
        # obs
        obs = tabela.loc[linha, "obs"]
        if not pd.isna(obs):
            pyautogui.write(obs)
        pyautogui.press('tab') # passa para o botão enviar
            
        
        # enviar
        pyautogui.press("enter")
        pyautogui.sleep(5)

        
        # voltar para o inicio da tela para o campo de código
        pyautogui.scroll(5000)
    
    
        

abrir_chrome()
login()
abrir_Base_de_dados()