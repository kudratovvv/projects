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
driver.get('https://demoqa.com/webtables')

input_first_name = 'Zero'
input_last_name = 'Max'
input_email = 'zero@gmail.com'
input_age = '20'
input_salary = '100'
input_department = 'department'



try:
    add_button = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, 'addNewRecordButton')))
    add_button.click()
    time.sleep(1)

    first_name = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, 'firstName')))
    first_name.send_keys(input_first_name)
    time.sleep(1)

    last_name = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, 'lastName')))
    last_name.send_keys(input_last_name)
    time.sleep(1)

    email = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, 'userEmail')))
    email.send_keys(input_email)
    time.sleep(1)

    age = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, 'age')))
    age.send_keys(input_age)
    time.sleep(1)

    salary = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, 'salary')))
    salary.send_keys(input_salary)
    time.sleep(1)

    department = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, 'department')))
    department.send_keys(input_department)
    time.sleep(1)

    submit_button = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, 'submit')))
    submit_button.click()
    time.sleep(1)

    rows = driver.find_elements(By.CLASS_NAME, 'rt-tr-group')
    found = any('zero@gmail.com' in row.txt for row in rows)
    assert found, 'No rows found'



except Exception as e:
    print(f'Error:{e}')
finally:
    driver.quit()