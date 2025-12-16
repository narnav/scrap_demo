import win32com.client as comclt
import time
import subprocess

# Open Notepad
subprocess.Popen(["notepad.exe"])
time.sleep(1)

wsh = comclt.Dispatch("WScript.Shell")
wsh.AppActivate("Notepad")  # select another application
wsh.SendKeys("Eyal")  # send the keys you want
# Wait for a short while to ensure Notepad processes the previous SendKeys

time.sleep(1)

# Send the Save As command (Alt + F + A)
wsh.SendKeys("%FA")

# Wait for a short while to ensure the Save As dialog appears
time.sleep(1)

# Type the filename you want to save (e.g., "example.txt")
filename = "example1.txt"
wsh.SendKeys(filename)
# Send the Enter key to confirm the file name and save
wsh.SendKeys("~")
wsh.SendKeys("%F4")
wsh.SendKeys("~")