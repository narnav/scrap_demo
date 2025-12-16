from selenium import webdriver
from selenium.webdriver.common.by import By
import time
from selenium.webdriver.common.keys import Keys


driver = webdriver.Chrome()
driver.get("https://www.youtube.com/watch?v=Xxm7KrELMgU")
time.sleep(12)
driver.quit()
exit()

# Get all anchor elements
username = driver.find_element(By.ID, "username")
# Clear any pre-filled text (optional)
username.clear()
time.sleep(2)
# Type a new email into the input field
username.send_keys("admin")


# Get all anchor elements
pas = driver.find_element(By.ID, "password")
# Clear any pre-filled text (optional)
pas.clear()
time.sleep(1)
# Type a new pas into the input field
pas.send_keys("1234")


# Find the login button and click it
login_button = driver.find_element(By.TAG_NAME, "button")  # You need to replace "login-button" with the actual ID or class of your login button
login_button.click()
time.sleep(15)
driver.quit()