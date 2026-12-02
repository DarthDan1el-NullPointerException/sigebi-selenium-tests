from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from config import LOGIN_PATH


class LoginPage:

    EMAIL = (By.NAME, "Email")
    PASSWORD = (By.NAME, "Password")
    SUBMIT = (By.CSS_SELECTOR, "button.btn-login")
    ERROR = (By.CSS_SELECTOR, ".alert-error")
    BODY = (By.TAG_NAME, "body")

    def __init__(self, driver, base_url):
        self.driver = driver
        self.base_url = base_url

    def open(self):
        self.driver.get(f"{self.base_url}{LOGIN_PATH}")
        return self

    def login(self, email, password):
        """Llena el formulario y lo envía."""
        self.driver.find_element(*self.EMAIL).clear()
        self.driver.find_element(*self.EMAIL).send_keys(email)
        self.driver.find_element(*self.PASSWORD).clear()
        self.driver.find_element(*self.PASSWORD).send_keys(password)
        self.driver.find_element(*self.SUBMIT).click()

    def error_visible(self, timeout=2):

        try:
            WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(self.ERROR)
            )
            return True
        except TimeoutException:
            return False

    def is_logged_in(self, timeout=5):

        try:
            WebDriverWait(self.driver, timeout).until(
                EC.text_to_be_present_in_element(self.BODY, "Bienvenido")
            )
            return True
        except TimeoutException:
            return False