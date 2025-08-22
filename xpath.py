from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
import  time

driver = webdriver.Chrome()
driver.get("https://import2ven.multitrack.trackingpremium.us/login")


usuario = driver.find_element(By.XPATH, "//input[@name='username']")
usuario.send_keys("rafael")
time.sleep(1)

clave = driver.find_element(By.XPATH,"//input[@name='password']")
clave.send_keys("rafael")
time.sleep(1)

boton = driver.find_element(By.XPATH,"//input[@id='login_submit']")
boton.click()
time.sleep(1)

driver.quit()