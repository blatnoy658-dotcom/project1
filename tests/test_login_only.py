from pages.login_page import LoginPage
from selenium.webdriver.support.ui import WebDriverWait


def test_login_only(driver):
    page = LoginPage(driver)

    # ДАННЫЕ ДЛЯ ВХОДА
    username = "SHAHZOD"
    password = "ledmonitor12345"

    page.open_login()

    page.login_username(username)
    page.login_password(password)
    page.click_login()

    # ЖДЁМ, ЧТО ПРОИЗОШЁЛ УХОД СО СТРАНИЦЫ ЛОГИНА
    WebDriverWait(driver, 2).until(
        lambda d: d.current_url != "https://shop-qa.vercel.app/#/login"
    )

    assert driver.current_url != "https://shop-qa.vercel.app/#/login"

