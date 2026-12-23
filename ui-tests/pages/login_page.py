from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import os
from dotenv import load_dotenv
from ui_config import BASE_URL

load_dotenv()


class LoginPage:
    USERNAME=(By.NAME, "username")
    PASSWORD=(By.NAME, "password")
    LOGIN_BUTTON=(By.CSS_SELECTOR, "button[type$='submit']")

    def __init__(self,driver):
        self.driver=driver
        self.wait=WebDriverWait(driver,20)

    def open_login_page(self):
        self.driver.get(f"{BASE_URL}/web/index.php/auth/login")

    def login_with_saved_credentials(self):
        self.open_login_page()
        username = os.getenv("ORANGEHRM_USERNAME")
        password = os.getenv("ORANGEHRM_PASSWORD")

        if not username or not password:
            raise ValueError("OrangeHRM credentials are missing from .env")

        self.login(username, password)
        
    def login(self, username, password):
        self.wait.until(EC.visibility_of_element_located(self.USERNAME)).send_keys(username)

        self.driver.find_element(*self.PASSWORD).send_keys(password)
        self.wait.until(EC.element_to_be_clickable(self.LOGIN_BUTTON)).click()
        self.wait.until(EC.url_contains("dashboard"))