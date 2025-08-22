from selenium import webdriver
from selenium.webdriver.common.by import By
import  time


driver = webdriver.Chrome()
driver.get("https://import2ven.multitrack.trackingpremium.us/login")

link_recuperacion = driver.find_element(By.LINK_TEXT, "¿Olvidó su contraseña?")
link_recuperacion.click()
time.sleep(2)

correo = driver.find_element(By.NAME, "form_email")
correo.send_keys("<EMAIL>")
time.sleep(2)

driver.quit()