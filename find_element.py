from selenium import webdriver
from selenium.webdriver.common.by import By
import  time

driver = webdriver.Chrome()
driver.get("https://import2ven.multitrack.trackingpremium.us/login")
driver.maximize_window()

correo = driver.find_element(By.ID, "username")
clave = driver.find_element(By.ID, "password")

correo.send_keys("rafael139")
time.sleep(5)
clave.send_keys("rafael13")
time.sleep(5)

boton = driver.find_element(By.ID, "login_submit")
boton.click()
time.sleep(5)

driver.quit()
