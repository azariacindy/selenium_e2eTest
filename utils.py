# utils.py
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

BASE_URL = "http://127.0.0.1:8000"

def setup_driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    return driver

def login(driver, username, password):
    driver.get(f"{BASE_URL}/login")

    # Tunggu sampai input username muncul
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.NAME, "username"))
    ).send_keys(username)

    driver.find_element(By.NAME, "password").send_keys(password)

    # Klik tombol login yang bertipe submit
    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "button[type='submit']"))
    ).click()

    # Tunggu sampai dashboard tampil
    WebDriverWait(driver, 10).until(EC.url_contains("/dashboard"))
    print("Login berhasil (utils.py)")
