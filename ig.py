import pyautogui
# Função para logar no instagram
def login():
    pyautogui.press('win')
    pyautogui.sleep(5)
    pyautogui.write('chrome')
    pyautogui.sleep(5)
    pyautogui.click(x=988, y= 466)
    pyautogui.sleep(5)
    pyautogui.hotkey('ctrl', 'l')
    pyautogui.sleep(5)
    pyautogui.write('https://www.instagram.com/')
    pyautogui.press('enter')
    pyautogui.sleep(5)

login()



