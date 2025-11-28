import time
from pyexpat.errors import messages

import pytest
import allure
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.common.exceptions import NoSuchElementException
from webdriver_manager.chrome import ChromeDriverManager

@pytest.fixture(scope="function")
def driver():
    """Инициализация браузера"""
    options = webdriver.ChromeOptions()
    options.add_argument("--disable-blink-features=AutomationControlled")
    # options.add_argument("--start-maximized")
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    yield driver
    driver.quit()

@allure.title("Проверка сообщений при неправильном логине и пароле на Datart.cz")
@allure.description("Тест проверяет три сценария: неправильный пароль, неправильный email и пустое поле пароля.")
def test_incorrect_login(driver):
    with allure.step('Открыть сайт datart.cz'):
        driver.get('https://www.datart.cz/')
        time.sleep(3)

    with allure.step('Принять cookies'):
        driver.find_element(By.ID, 'c-p-bn').click()
        time.sleep(1)

    with allure.step('Попытка входа с неправильным паролем'):
        try:
            driver.find_element(By.ID, 'head-login-sign-up').click()
            time.sleep(1)

            email = driver.find_element(By.ID, 'frm-login')
            email.send_keys('none@email.com')

            password = driver.find_element(By.ID, 'frm-password')
            password.send_keys('12345')

            submit = driver.find_element(By.CSS_SELECTOR, 'button.btn.btn-login')
            submit.click()
            time.sleep(5)


            message = driver.find_element(By.CLASS_NAME, 'alert-box-text').text
            assert message == 'Zadali jste špatné údaje. Zkuste to znovu.', f'А message was expected to be "{message}" '


        except NoSuchElementException:
            allure.attach("Не удалось найти элемент при вводе неправильного пароля", "Ошибка",
                          allure.attachment_type.TEXT)
            pytest.fail("Не удалось выполнить проверку неправильного пароля")

    # with allure.step('Попытка входа с неправильным email'):
    #     try:
    #         print()
    #
    #     except NoSuchElementException:
    #         allure.attach("Не удалось найти элемент при вводе неправильного пароля", "Ошибка",
    #                       allure.attachment_type.TEXT)
    #         pytest.fail("Не удалось выполнить проверку неправильного пароля")
    #
    # with allure.step('Попытка входа с пустым поле пароля'):
    #     try:
    #         print()
    #
    #     except NoSuchElementException:
    #         allure.attach("Не удалось найти элемент при вводе неправильного пароля", "Ошибка",
    #                       allure.attachment_type.TEXT)
    #         pytest.fail("Не удалось выполнить проверку неправильного пароля")