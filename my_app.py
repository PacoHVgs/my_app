import pyautogui
import time

while True:
    x, y = pyautogui.position()
    print(f"Current mouse position: ({x}, {y})")

    pyautogui.moveTo(x + 500, y + 500, duration=0.9999)
    pyautogui.moveTo(x, y, duration=0.9999)

    time.sleep(60)

    pyautogui.press("shift")
    print("Presioné la tecla Shift")
    time.sleep(60)
