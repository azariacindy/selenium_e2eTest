# test_login.py
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import unittest

BASE_URL = "http://127.0.0.1:8000"

class TestLogin(unittest.TestCase):
    def setUp(self):
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()

    def tearDown(self):
        self.driver.quit()

    # Login Valid
    def test_login_valid(self):
        driver = self.driver
        driver.get(f"{BASE_URL}/login")

        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.NAME, "username"))
        ).send_keys("admin")
        driver.find_element(By.NAME, "password").send_keys("12345678")

        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "button[type='submit']"))
        ).click()

        WebDriverWait(driver, 10).until(EC.url_contains("/dashboard"))
        self.assertIn("/dashboard", driver.current_url)
        print("Login valid berhasil!")

    # Login Invalid Username
    def test_login_invalid_username(self):
        driver = self.driver
        driver.get(f"{BASE_URL}/login")

        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.NAME, "username"))
        ).send_keys("salahuser")
        driver.find_element(By.NAME, "password").send_keys("12345678")

        driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

        # Tunggu pesan error muncul
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.TAG_NAME, "body"))
        )
        page_source = driver.page_source.lower()
        self.assertTrue("invalid" in page_source or "salah" in page_source)
        print("Login invalid username berhasil ditolak!")

    # Login Invalid Password
    def test_login_invalid_password(self):
        driver = self.driver
        driver.get(f"{BASE_URL}/login")

        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.NAME, "username"))
        ).send_keys("admin")
        driver.find_element(By.NAME, "password").send_keys("wrongpass")

        driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.TAG_NAME, "body"))
        )
        page_source = driver.page_source.lower()
        self.assertTrue("invalid" in page_source or "salah" in page_source)
        print("Login invalid password berhasil ditolak!")

    # Login Empty Fields
    def test_login_empty(self):
        driver = self.driver
        driver.get(f"{BASE_URL}/login")

        # Klik tombol tanpa isi apa pun
        driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

        WebDriverWait(driver, 5).until(
            EC.presence_of_element_located((By.TAG_NAME, "body"))
        )
        page_source = driver.page_source.lower()

        # Cek validasi
        self.assertTrue("required" in page_source or "harus diisi" in page_source)
        print("Login empty menampilkan validasi dengan benar!")

if __name__ == "__main__":
    unittest.main()
