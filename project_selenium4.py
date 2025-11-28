import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.action_chains import ActionChains

# Опции браузера
options = webdriver.ChromeOptions()
options.add_argument("--disable-blink-features=AutomationControlled")
options.add_argument("--start-maximized")

# Инициализация браузера
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)


# "https://demoqa.com"
driver.get('https://demoqa.com/buttons')
# time.sleep()

try:
# / html / body / div[2] / div / div / div / div[2] / div[2] / div[3] / button
    header = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, '//*[@id="app"]/div/div/div/div[2]/div[2]/h1')))
    assert header.is_displayed(), 'Header not found'
    print('Header found: Buttons')

    click_me_button = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, '//button[text()="Click Me"]')))
    click_me_button.click()
    print(f"The button: {click_me_button.text} was clicked")
    time.sleep(3)

    success_message = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, 'dynamicClickMessage')))
    print(f"Success message: {success_message.text}")

    compare_text = 'You have done a dynamic click'

    # if success_message.text != compare_text:
    #     raise Exception('Error: Text does not match')
    # else:
    #     print('text is equal')
    assert success_message.text == compare_text, 'Text does not match'
    print(success_message.text)




    right_click_button = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, 'rightClickBtn')))

    actions = ActionChains(driver)  # Создаём цепочку действий
    actions.context_click(right_click_button).perform()  # Правый клик
    print(f"Right click button: {right_click_button.text}")

    right_click_message = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, 'rightClickMessage')))
    compt_text = 'You have done a right click'
    assert right_click_button.text != compt_text, 'Text not matched'
    print(right_click_message.text)



    time.sleep(3)


except Exception as e:
    print(f'Error:{e}')
finally:
    driver.quit()