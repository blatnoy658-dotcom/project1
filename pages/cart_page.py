from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# noinspection PyBroadException
class CartPage:

    # ===== КАТАЛОГ =====
    PRODUCT_ADD_BUTTONS = (By.CSS_SELECTOR, 'button[class*="products_item_btn"]')

    # ===== КОРЗИНА =====
    OPEN_CART_BUTTON = (By.CSS_SELECTOR, 'a[href="#/cart"]')
    CART_ITEM = (By.CSS_SELECTOR, 'div[class*="cart_item"]')

    # Кнопки внутри корзины
    PLUS_BUTTON = (By.CSS_SELECTOR, 'button[class*="cart_item_right_plus"]')
    MINUS_BUTTON = (By.CSS_SELECTOR, 'button[class*="cart_item_right_minus"]')
    DELETE_BUTTON = (By.CSS_SELECTOR, 'button[class*="cart_item_right_delete"]')

    # Количество товара
    PRODUCT_COUNT = (By.XPATH,"//button[contains(@class,'cart_item_right_minus')]/following-sibling::span[1]")

    # Уведомления Toastify
    TOAST = (By.CSS_SELECTOR, "div.Toastify__toast")

    # Подтверждение удаления
    CONFIRM_YES = (By.XPATH, "//button[normalize-space(text())='Да']")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 3)

    # ===== AUXILIARY METHODS =====
    def wait_toast_disappear(self):
        try:
            self.wait.until(EC.invisibility_of_element_located(self.TOAST))
        except:
            pass

    # ===== ADD DIFFERENT PRODUCTS =====
    def add_n_different_products(self, n):
        buttons = self.wait.until(
            EC.presence_of_all_elements_located(self.PRODUCT_ADD_BUTTONS)
        )
        for i in range(n):
            buttons[i].click()
            self.wait_toast_disappear()

    # ===== OPEN CART =====
    def open_cart(self):
        self.wait.until(EC.element_to_be_clickable(self.OPEN_CART_BUTTON)).click()

    # ===== CHECK CART =====
    def is_cart_not_empty(self):
        return self.wait.until(EC.visibility_of_element_located(self.CART_ITEM)).is_displayed()

    # ===== QUANTITY =====
    def get_product_count(self):
        return int(self.wait.until(EC.visibility_of_element_located(self.PRODUCT_COUNT)).text)

    def increase_product_quantity(self):
        self.wait_toast_disappear()
        element = self.wait.until(EC.presence_of_element_located(self.PLUS_BUTTON))
        self.driver.execute_script("arguments[0].click();", element)
        self.wait_toast_disappear()

    def decrease_product_quantity(self):
        self.wait_toast_disappear()
        element = self.wait.until(EC.presence_of_element_located(self.MINUS_BUTTON))
        self.driver.execute_script("arguments[0].click();", element)
        self.wait_toast_disappear()

    # ✅ ШАГ 3: УВЕЛИЧИТЬ КОЛИЧЕСТВО У ВСЕХ ТОВАРОВ НА +1 (6 → 12)
    def increase_quantity_for_all_products_by_one(self):
        self.wait_toast_disappear()

        plus_buttons = self.wait.until(
            EC.presence_of_all_elements_located(
                (By.CSS_SELECTOR, 'button[class*="cart_item_right_plus"]')
            )
        )

        for btn in plus_buttons:
            self.driver.execute_script("arguments[0].click();", btn)
            self.wait_toast_disappear()

    # ✅ ШАГ 4: УМЕНЬШИТЬ КОЛИЧЕСТВО У ВСЕХ ТОВАРОВ НА -1 (12 → 6)
    def decrease_quantity_for_all_products_by_one(self):
        self.wait_toast_disappear()

        minus_buttons = self.wait.until(
            EC.presence_of_all_elements_located(
                (By.CSS_SELECTOR, 'button[class*="cart_item_right_minus"]')
            )
        )

        for btn in minus_buttons:
            self.driver.execute_script("arguments[0].click();", btn)
            self.wait_toast_disappear()

    def delete_all_products_from_cart(self):
        while True:
            try:
                # Берём первый товар в корзине
                item = self.wait.until(
                    EC.presence_of_element_located((By.CSS_SELECTOR, 'div[class*="cart_item"]'))
                )

                # Кнопка удаления внутри товара
                delete_btn = item.find_element(
                    By.CSS_SELECTOR, 'button[class*="cart_item_right_delete"]'
                )

                # Кликаем через JS (устойчиво к toast)
                self.driver.execute_script("arguments[0].click();", delete_btn)

                # Подтверждаем, если появляется окно
                self.confirm_yes()

                self.wait_toast_disappear()
            except:
                # ✅ Больше товаров нет → выходим из цикла
                break

    def confirm_yes(self):
        try:
            yes_btn = WebDriverWait(self.driver, 2).until(
                EC.presence_of_element_located((By.XPATH, "//button[normalize-space(text())='Да']"))
            )
            self.driver.execute_script("arguments[0].click();", yes_btn)
            self.wait_toast_disappear()
        except:
            # ✅ Если окна подтверждения нет — это НОРМАЛЬНО
            pass

    def is_cart_empty(self):
        return len(
            self.driver.find_elements(By.CSS_SELECTOR, 'div[class*="cart_item"]')
        ) == 0

    def go_home(self):
        go_home = (By.CSS_SELECTOR, 'a[href="#/"]')

        btn = self.wait.until(EC.element_to_be_clickable(go_home))
        btn.click()

        # Ожидаем переход на главную
        self.wait.until(
            lambda d: d.current_url == "https://shop-qa.vercel.app/#/"
        )

    SEARCH_INPUT = (By.CSS_SELECTOR, 'input[class*="search_box_input"]')
    SEARCH_BUTTON = (By.CSS_SELECTOR, 'button[class*="search_btn"]')

    def search_product(self, text):
        search_input = self.wait.until(
            EC.visibility_of_element_located(self.SEARCH_INPUT)
        )
        search_input.clear()
        search_input.send_keys(text)

        self.wait.until(
            EC.element_to_be_clickable(self.SEARCH_BUTTON)
        ).click()

    def search_product2(self, text):
        search_input = self.wait.until(
            EC.visibility_of_element_located(self.SEARCH_INPUT)
        )
        search_input.clear()
        search_input.send_keys(text)

        self.wait.until(
            EC.element_to_be_clickable(self.SEARCH_BUTTON)
        ).click()

    def search_product3(self, text):
        search_input = self.wait.until(
            EC.visibility_of_element_located(self.SEARCH_INPUT)
        )
        search_input.clear()
        search_input.send_keys(text)

        self.wait.until(
            EC.element_to_be_clickable(self.SEARCH_BUTTON)
        ).click()


    # ✅ ПАГИНАЦИЯ
    PAGE_2 = (By.XPATH, "//a[@aria-label='Page 2']")
    PAGE_3 = (By.XPATH, "//a[@aria-label='Page 3']")
    PAGE_4 = (By.XPATH, "//a[@aria-label='Page 4']")
    PAGE_5 = (By.XPATH, "//a[@aria-label='Page 5']")

    def go_to_page_2_3_4_5(self):
        self.wait.until(EC.element_to_be_clickable(self.PAGE_2)).click()
        time.sleep(3)

        self.wait.until(EC.element_to_be_clickable(self.PAGE_3)).click()
        time.sleep(3)

        self.wait.until(EC.element_to_be_clickable(self.PAGE_4)).click()
        time.sleep(3)

        self.wait.until(EC.element_to_be_clickable(self.PAGE_5)).click()
        time.sleep(3)

    # ===== SORTING =====
    SORT_DROPDOWN = (By.CSS_SELECTOR, "div.css-hlgwow")
    SORT_INPUT = (By.CSS_SELECTOR, "input[id*='react-select'][type='text']")
    SORT_OPTION_NAME = (By.XPATH, "//div[contains(@class,'option') and contains(text(),'Названию')]")
    SORT_OPTION_RATING = (By.XPATH, "//div[contains(@class,'option') and contains(text(),'Рейтингу')]")
    SORT_OPTION_PRICE = (By.XPATH, "//div[contains(@class,'option') and contains(text(),'Цене')]")

    def sort_by_name_rating_price(self):
        self.select_sort_option("Названию")
        self.select_sort_option("Рейтингу")
        self.select_sort_option("Цене")

    def select_sort_option(self, text):
     # Открываем dropdown
     dropdown = self.wait.until(EC.element_to_be_clickable(self.SORT_DROPDOWN))
     dropdown.click()
     time.sleep(0.5)

     # Нажимаем по input, чтобы появился список
     inp = self.wait.until(EC.element_to_be_clickable(self.SORT_INPUT))
     inp.send_keys(text)
     time.sleep(1.5)

     # Выбираем пункт
     option = self.wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, f"//div[contains(@class,'option')][contains(text(), '{text}')]")
         )
     )
     option.click()
     time.sleep(1.5)

    # ===== LOGOUT (ФИНАЛЬНАЯ ВЕРСИЯ) =====

    LOGOUT_BUTTON = (By.XPATH, "//button[contains(., 'Выйти')]")
    CONFIRM_LOGOUT_YES = (By.XPATH, "//button[normalize-space()='Да']")

    def logout(self):
        print(">>> LOGOUT METHOD CALLED <<<")  # ✅ ДЛЯ ДИАГНОСТИКИ

        self.wait_toast_disappear()

        self.driver.execute_script("window.scrollTo(0, 0);")
        time.sleep(1)

        logout_btn = WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located(self.LOGOUT_BUTTON)
        )

        self.driver.execute_script("arguments[0].click();", logout_btn)
        time.sleep(1)
    def confirm_logout_if_needed(self):
        try:
            yes_btn = WebDriverWait(self.driver, 5).until(
                EC.element_to_be_clickable(self.CONFIRM_LOGOUT_YES)
            )
            time.sleep(1)
            self.driver.execute_script("arguments[0].click();", yes_btn)
        except:
            pass











