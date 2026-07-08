import pyautogui

# Função para mover o mouse e extrair as coordenadas em X e Y como no plano cartesiano  
def move_mouse():
    try:
        while True:
            pyautogui.sleep(5)
            print("Posição do mouse com autogui.position", pyautogui.position())
            pyautogui.sleep(1)
    except KeyboardInterrupt:
        print("\n Programa encerrado")
        pyautogui.sleep(5)
        return pyautogui.position()

cordenadaX, cordenadaY = move_mouse()

print(f"Cordenada X: {cordenadaX} e Cordenada Y: {cordenadaY}")