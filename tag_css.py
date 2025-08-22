from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome()
driver.get("https://import2ven.multitrack.trackingpremium.us/login")
time.sleep(1)


usuario = driver.find_element(By.CSS_SELECTOR,"input[id='username']")
time.sleep(1)
clave = driver.find_element(By.CSS_SELECTOR,"input[id='password']")
time.sleep(1)

usuario.send_keys("rafael139")
time.sleep(1)
clave.send_keys("rafael13")
time.sleep(1)

boton = driver.find_element(By.CSS_SELECTOR,".btn-primary")
boton.click()
time.sleep(6)

driver.quit()


