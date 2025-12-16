import pyautogui
import time
import subprocess


# Open Microsoft Paint
subprocess.Popen(["mspaint.exe"])


time.sleep(2)




pyautogui.moveTo(400, 300)
pyautogui.mouseDown()

pyautogui.moveTo(600, 300, duration=0.5)
pyautogui.moveTo(600, 500, duration=0.5)
pyautogui.moveTo(400, 500, duration=0.5)
pyautogui.moveTo(400, 300, duration=0.5)
for i in range(5):
    pyautogui.mouseDown()
    pyautogui.moveTo(600 + (10 *i), 300 + (10 *i), duration=0.5)
    pyautogui.moveTo(600 + (10 *i), 500 + (10 *i), duration=0.5)
    pyautogui.moveTo(400+ (10 *i), 500 + (10 *i), duration=0.5)
    pyautogui.moveTo(400 + (10 *i), 300+ (10 *i) , duration=0.5)

    pyautogui.mouseUp()


