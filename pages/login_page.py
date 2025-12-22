from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


# noinspection PyBroadException
class LoginPage:
    LOGIN_URL = "https://shop-qa.vercel.app/#/login"

    # ===== ВХОД ПО LOGIN + PASSWORD =====
    USERNAME_INPUT = (By.CSS_SELECTOR, "#root div.form form div:nth-child(1) input")
    PASSWORD_INPUT = (By.CSS_SELECTOR, "#root div.form form div:nth-child(2) input")
    LOGIN_BUTTON = (By.CSS_SELECTOR,"#root div.form form button")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 2)

    def open_login(self):
        self.driver.get(self.LOGIN_URL)

    def login_username(self, username):
        el = self.wait.until(EC.visibility_of_element_located(self.USERNAME_INPUT))
        el.clear()
        el.send_keys(username)

    def login_password(self, password):
        el = self.wait.until(EC.visibility_of_element_located(self.PASSWORD_INPUT))
        el.clear()
        el.send_keys(password)

    def click_login(self):
        self.wait.until(EC.element_to_be_clickable(self.LOGIN_BUTTON)).click()


