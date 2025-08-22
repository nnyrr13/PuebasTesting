from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome()
driver.get("https://import2ven.multitrack.trackingpremium.us/login")
time.sleep(1)

correo = driver.find_element(By.CSS_SELECTOR,"input.form-control")
clave = driver.find_element(By.CSS_SELECTOR,"#password")

correo.send_keys("rafael139")
clave.send_keys("rafael13")

boton = driver.find_element(By.CSS_SELECTOR,"button.btn")
boton.click()
time.sleep(1)

driver.quit()