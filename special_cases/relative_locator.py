import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.relative_locator import locate_with
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec

# Для работы относительных локаторов необходимо импортировать класс with_tag_name (или with_name / with_id) из модуля selenium.webdriver.support.relative_locator.

# Инициализация драйвера (например, для Chrome)
driver = webdriver.Chrome()
driver.get("https://qa-guru.github.io/one-page-form/text-box.html")
driver.maximize_window()
time.sleep(3)
# Находим label, затем поле ввода под ним
# TODO: Fixed!
full_name_label = driver.find_element(By.XPATH, "//label[text()='Full Name']")
full_name_input = driver.find_elements(
    locate_with(By.TAG_NAME, "input").to_right_of(full_name_label)
)[0]
full_name_input.send_keys("Ivan Ivanov")

time.sleep(3)
# Находим поле Full Name и вводим email в поле НАД кнопкой Submit (или другим элементом)
# TODO: Fixed!
submit_btn = driver.find_element(By.ID, "submit")
email_input = driver.find_element(locate_with(By.TAG_NAME, "input").above(submit_btn))
email_input.send_keys("ivan@example.com")

time.sleep(3)
# Поиск элемента, расположенного около определенного текста
# TODO: Fix me - что фиксить то?
label_element = driver.find_element(By.XPATH, "//label[text()='Current Address']")
address_textarea = driver.find_element(locate_with(By.TAG_NAME, "textarea").near(label_element))
address_textarea.send_keys("г. Минск, ул. Академическая")


# Надо закрыть баннер
driver.get("https://qa-guru.github.io/one-page-form/automation-practice-form.html")

close_banner = WebDriverWait(driver, 10).until(
    ec.element_to_be_clickable((By.CSS_SELECTOR, "button[aria-label='Close']"))
)
close_banner.click()
# time.sleep(3)
# Если радиокнопки или чекбоксы стоят в ряд, можно искать левый элемент
# TODO: Fixed!

second_radio = driver.find_element(By.ID, "gender-radio-2")
first_radio = driver.find_element(locate_with(By.TAG_NAME, "input").to_left_of(second_radio))
first_radio.click()

time.sleep(3)
# Ищем элемент справа от первого найденного радиобатона
# TODO: Fix me
first_radio = driver.find_element(By.ID, "gender-radio-1")
second_radio = driver.find_element(locate_with(By.TAG_NAME, "input").to_right_of(first_radio))
second_radio.click()
time.sleep(3)

driver.quit()