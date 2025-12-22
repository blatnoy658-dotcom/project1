import time

from selenium.webdriver.support.ui import WebDriverWait

from pages.cart_page import CartPage
from pages.login_page import LoginPage


def test_cart_full_flow(driver):
    # ===== ШАГ 1: ЛОГИН =====
    login_page = LoginPage(driver)

    username = "SHAHZOD"
    password = "ledmonitor12345"

    login_page.open_login()
    login_page.login_username(username)
    login_page.login_password(password)
    login_page.click_login()

    WebDriverWait(driver, 3).until(
        lambda d: d.current_url != "https://shop-qa.vercel.app/#/login"
    )

    # ===== ШАГ 2: ДОБАВЛЯЕМ 6 ТОВАРОВ =====
    cart_page = CartPage(driver)
    cart_page.add_n_different_products(3)

    cart_page.open_cart()
    assert cart_page.is_cart_not_empty()

    # ===== ШАГ 3: УВЕЛИЧИВАЕМ → 12 =====
    cart_page.increase_quantity_for_all_products_by_one()
    assert cart_page.get_product_count() == 2  # проверяем первый товар

    time.sleep(3)  # ⏸ ПАУЗА 3.5 СЕКУНДЫ

    # ===== ШАГ 4: УМЕНЬШАЕМ → 6 =====
    cart_page.decrease_quantity_for_all_products_by_one()
    assert cart_page.get_product_count() == 1

    # ===== ШАГ 5: УДАЛЯЕМ ПО ОДНОМУ → КОРЗИНА ПУСТАЯ =====
    cart_page.delete_all_products_from_cart()
    assert cart_page.is_cart_empty()

    # ===== ШАГ 6: ВОЗВРАТ НА ГЛАВНУЮ =====
    cart_page.go_home()
    assert "#/" in driver.current_url
    time.sleep(3)

    # ===== ШАГ 7: ПОИСК ЛЮБОГО ТОВАРА =====
    cart_page.search_product("Razza")  # можно написать любое слово
    time.sleep(3)

    cart_page.search_product("Dollar")  # можно написать любое слово
    time.sleep(3)

    cart_page.search_product("Salsa")  # можно написать любое слово
    time.sleep(3)


    # ===== ШАГ 8: ВОЗВРАТ НА ГЛАВНУЮ =====
    cart_page.go_home()
    assert "#/" in driver.current_url
    time.sleep(3)

    # ===== ШАГ 9: ПАГИНАЦИЯ 2 → 3 → 4 → 5 =====
    cart_page.go_to_page_2_3_4_5()

    # ===== ШАГ 10: ФИНАЛЬНЫЙ ВОЗВРАТ НА ГЛАВНУЮ =====
    cart_page.go_home()
    assert "#/" in driver.current_url
    time.sleep(3)

    # ===== ШАГ 11: СОРТИРОВКА ТОВАРОВ =====
    cart_page.sort_by_name_rating_price()

    time.sleep(3)

    cart_page.go_home()
    time.sleep(2)

    cart_page.logout()
    cart_page.confirm_logout_if_needed()

    WebDriverWait(driver, 5).until(
        lambda d: "#/login" in d.current_url
    )


