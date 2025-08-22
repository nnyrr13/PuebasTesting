from selenium import webdriver
from selenium.webdriver.common.by import By
import  time

controlador = webdriver.Chrome()

controlador.get("https://import2ven.multitrack.trackingpremium.us/login")
time.sleep(5)

usuario = controlador.find_element_by_name("_username")
clave = controlador.find_element_by_name("_password")
time.sleep(1)

usuario.send_keys("rafael139")
time.sleep(3)
clave.send_keys("rafael13")
time.sleep(3)

boton = controlador.find_element_by_name("login_submit")
boton.click()
time.sleep(10)

controlador.quit()