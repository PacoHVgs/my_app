import pyautogui
import time

while True:
    pyautogui.press("ctrl")
    print("Presioné la tecla Ctrl")

    time.sleep(60)

    pyautogui.press("shift")
    print("Presioné la tecla Shift")
    time.sleep(60)
