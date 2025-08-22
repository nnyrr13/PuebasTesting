from selenium import webdriver
from selenium.webdriver.common.by import By
import  time


controlador = webdriver.Chrome()
controlador.get("https://import2ven.multitrack.trackingpremium.us/login")
time.sleep(1)

usuario = controlador.find_element(By.ID, "username")
time.sleep(5)
clave = controlador.find_element(By.ID, "password")
time.sleep(1)

usuario.send_keys("rafael139")
time.sleep(5)
clave.send_keys("rafael13")
time.sleep(5)

boton = controlador.find_element(By.ID, "login_submit")

boton.click()
time.sleep(5)

controlador.quit()
