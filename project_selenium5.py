from selenium import webdriver
import time
import random
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException, ElementNotInteractableException, \
    StaleElementReferenceException, TimeoutException
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import allure

# Опции браузера
options = webdriver.ChromeOptions()
options.add_argument("--disable-blink-features=AutomationControlled")
options.add_argument("--start-maximized")

# Инициализация браузера
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)


@allure.feature("Корзина товаров")
@allure.story("Добавление случайных товаров в корзину")
def add_to_cart_test():
    with allure.step("Открываем сайт dracek.cz"):
        driver.get("https://www.dracek.cz/")

    with allure.step("Принимаем куки"):
        # Ожидание загрузки страницы и принятия куки
        try:
            cookie_button = WebDriverWait(driver, 10).until(
                EC.element_to_be_clickable((By.XPATH, '//a[@class="__cookiesNlink __cookiesSuccess"]'))
            )
            cookie_button.click()
        except TimeoutException:
            print("Куки уже приняты или кнопка не найдена.")

    try:
        with allure.step("Выбираем случайную категорию"):
            categories = WebDriverWait(driver, 10).until(
                EC.presence_of_all_elements_located((By.XPATH, '//li[@class="mega-drop-down"]'))
            )

            if categories:
                random_category = random.choice(categories)
                random_category.click()
                print('Перешли в случайную категорию.')
            else:
                print('Категории не найдены.')
                driver.quit()
                return

        add_products = 0
        total_product_count = 5

        processed_count = 0
        seen_ids = set()

        while add_products < total_product_count:
            with allure.step('Добавляем товары в корзину '):
                add_to_cart_buttons = driver.find_elements(By.CSS_SELECTOR, 'a.btn.main-action.buyButton')

                if processed_count >= len(add_to_cart_buttons):
                    with allure.step('Подгружаем новую порцию товаров'):
                        before = len(add_to_cart_buttons)
                        driver.execute_script('window.scrollTo(0, document.body.scrollHeight);')
                        try:
                            next_btn = WebDriverWait(driver, 10).until(
                                EC.element_to_be_clickable((By.CSS_SELECTOR, 'a.btn.j-more-products.nextProducts'))
                            )

                            driver.execute_script("arguments[0].scrollIntoView(true);", next_btn)
                            next_btn.click()

                            # Ждём пока количество кнопок увеличится
                            WebDriverWait(driver, 10).until(
                                lambda d: len(d.find_elements(By.CSS_SELECTOR, "a.btn.main-action.buyButton")) > before
                            )
                            # После подгрузки начинаем новую итерацию цикла, чтобы перечитать список
                            continue
                        except TimeoutException:
                            print("Больше товаров не подгружается, завершаем.")
                            break

                for i in range(processed_count, len((add_to_cart_buttons))):
                    if add_products >= total_product_count:
                        break

                    btn = add_to_cart_buttons[i]
                    try:
                        item_id = btn.get_attribute('data-itemid')
                        if item_id in seen_ids:
                            continue

                        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", btn)
                        time.sleep(0.2)
                        driver.execute_script('arguments[0].click();', btn)

                        try:
                            back_button = WebDriverWait(driver, 10).until(
                                EC.element_to_be_clickable(
                                    (By.CSS_SELECTOR, 'a.btn.modalGreyButton.btn-lg.dCloseModal'))
                            )
                            time.sleep(0.2)
                            back_button.click()

                            WebDriverWait(driver, 10).until(
                                EC.invisibility_of_element_located(
                                    (By.CSS_SELECTOR, "div.modal.in, div.modal.show")
                                )
                            )
                        except (NoSuchElementException, ElementNotInteractableException, TimeoutException):
                            # Если модалка не появилась/не закрылась — пробуем идти дальше
                            pass

                        seen_ids.add(item_id)
                        add_products += 1

                    except (ElementNotInteractableException, StaleElementReferenceException):
                        break

                processed_count = len(driver.find_elements(By.CSS_SELECTOR, "a.btn.main-action.buyButton"))

            with allure.step('Проверяем результаты теста'):
                print(f"Тест завершён: добавлено {add_products} товаров в корзину.")

            # kosik = '7'

            # assert add_products == int(kosik), ''



    except Exception as e:
        allure.attach(driver.get_screenshot_as_png(), name="screenshot_on_error",
                      attachment_type=allure.attachment_type.PNG)
        print(f"Произошла ошибка: {e}")
    finally:
        driver.quit()


add_to_cart_test()
