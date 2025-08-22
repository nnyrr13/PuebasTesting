from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome()
driver.get("https://import2ven.multitrack.trackingpremium.us/login")

time.sleep(1)

varios = driver.find_elements(By.CLASS_NAME, "form_control")

for vario in varios:
    time.sleep(3)
    vario.send_keys("rafael13")

