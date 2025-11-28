# Импортируем нужные модули для работы с браузером и веб-элементами
import time
import allure
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys


@allure.feature("Datart.cz")
@allure.story("Поиск товаров по ключевому слову")
@allure.title("Проверка поиска по запросу 'mavic'")
@pytest.mark.parametrize("keyword", ["mavic"])
def test_search_keyword(keyword):
    # Опции браузера
    with allure.step("Настраиваем браузер Chrome"):
        options = webdriver.ChromeOptions()
        options.add_argument("--disable-blink-features=AutomationControlled")
        options.add_argument("--start-maximized")

        driver = webdriver.Chrome(
            service=Service(ChromeDriverManager().install()),
            options=options
        )

    try:
        with allure.step("Открываем сайт Datart.cz"):
            driver.get(url="https://www.datart.cz/")
            time.sleep(3)

        with allure.step("Принимаем cookies"):
            driver.find_element(By.XPATH, '//*[@id="c-p-bn"]').click()
            time.sleep(2)

        with allure.step(f"Выполняем поиск по ключевому слову: {keyword}"):
            search_input = driver.find_element(By.XPATH, "//input[@type='search']")
            search_input.send_keys(keyword)
            search_input.send_keys(Keys.ENTER)

        with allure.step("Ожидаем появления списка товаров"):
            WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.XPATH, "//div[@class='col-md-6 col-xl-4']"))
            )

        with allure.step("Проверяем найденные товары"):
            products = driver.find_elements(By.XPATH, "//div[@class='col-md-6 col-xl-4']")
            count = 0  # Счетчик товаров, содержащих заданное слово

            for product in products:
                title = product.find_element(By.XPATH, ".//h3[@class='item-title']")
                description = product.find_element(By.XPATH, ".//div[@class='item-description']")

                if keyword.lower() in title.text.lower() or keyword.lower() in description.text.lower():
                    count += 1

            # Добавляем результат проверки в отчёт
            allure.attach(
                f"Найдено {count} товаров по слову '{keyword}'",
                name="Результаты поиска",
                attachment_type=allure.attachment_type.TEXT
            )

        time.sleep(6)

        with allure.step("Проверяем, что найдено не менее двух товаров"):
            assert count >= 2, f"Проверка не пройдена — найдено {count} товаров"
            print(f"Проверка пройдена: найдено {count} упоминаний ключевого слова '{keyword}'.")

        with allure.step("Тест завершён успешно"):
            pass

    except Exception as e:
        with allure.step("Ошибка во время выполнения теста"):
            allure.attach(driver.get_screenshot_as_png(),
                          name="Ошибка - скриншот страницы",
                          attachment_type=allure.attachment_type.PNG)
            raise e

    finally:
        driver.quit()
