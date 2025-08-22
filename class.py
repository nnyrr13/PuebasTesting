from selenium import webdriver
from selenium.webdriver.common.by import By
import  time

from name import boton

driver = webdriver.Chrome()
driver.get("https://import2ven.multitrack.trackingpremium.us/login")
time.sleep(5)

email = driver.find_element_by_class_name("form-control")
time.sleep(1)
clave = driver.find_element_by_class_name("form-control")
time.sleep(1)

email.send_keys("rafael139")
time.sleep(3)
clave.send_keys("rafael13")
time.sleep(13)

boton = driver.find_element_by_class_name("btn btn-primary")
boton.click()
time.sleep(5)

driver.close()