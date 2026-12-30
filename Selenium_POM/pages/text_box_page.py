from pages.base_page import BasePage
from selenium.webdriver.common.by import By
import allure


class TextBoxPage(BasePage):
    URL = "https://qa-guru.github.io/one-page-form/text-box.html"  # Частный случай

    # Локаторы элементов формы
    FULL_NAME = (By.ID, "userName")
    EMAIL = (By.ID, "userEmail")
    CURRENT_ADDRESS = (By.ID, "currentAddress")
    PERMANENT_ADDRESS = (By.ID, "permanentAddress")
    SUBMIT_BUTTON = (By.ID, "submit")

    # Локаторы результирующего блока (вывода данных)
    OUTPUT_BOX = (By.ID, "output")
    OUTPUT_NAME = (By.ID, "name")
    OUTPUT_EMAIL = (By.ID, "email")
    OUTPUT_CUR_ADDR = (By.CSS_SELECTOR, "#output #currentAddress")
    OUTPUT_PERM_ADDR = (By.CSS_SELECTOR, "#output #permanentAddress")

    @allure.step("Открываем страницу TextBox")
    def open(self):
        self.open_url(self.URL)
        return self

    @allure.step("Заполняем форму")
    def fill_form(self, name=None, email=None, cur_addr=None, perm_addr=None):
        fields = {
            self.FULL_NAME: name,
            self.EMAIL: email,
            self.CURRENT_ADDRESS: cur_addr,
            self.PERMANENT_ADDRESS: perm_addr
        }

        for locator, value in fields.items():
            if value is not None:
                self.input_text(locator, value)

        return self

    # В Python выделять low level action-ы в отдельные методы не принято
    @allure.step("Заполняем ФИО")
    def fill_in_full_name(self, name):
        self.input_text(self.FULL_NAME, name)

    @allure.step("Кликаем submit")
    def submit(self):
        # Прокрутка до кнопки и клик через JS, если перекрыта футером
        self.scroll_to_element(self.SUBMIT_BUTTON)
        self.click_element_js(self.SUBMIT_BUTTON)
        return self  # NOTE: for Fluent Interface Implementation

    @allure.step("Получаем введенные данные")
    def get_output_data(self):
        if not self.driver.find_elements(*self.OUTPUT_BOX):
            return None

        if not self.driver.find_element(*self.OUTPUT_BOX).is_displayed():
            return None

        # Парсинг строк (удаляем префиксы вроде 'Name:')
        name = self.get_element_text(self.OUTPUT_NAME).replace("Name:", "").strip()
        email = self.get_element_text(self.OUTPUT_EMAIL).replace("Email:", "").strip()
        cur_addr = self.get_element_text(self.OUTPUT_CUR_ADDR).replace("Current Address :", "").strip()
        perm_addr = self.get_element_text(self.OUTPUT_PERM_ADDR).replace("Permananet Address :", "").strip()

        return {"name": name, "email": email, "cur_addr": cur_addr, "perm_addr": perm_addr}

    @allure.step("Проверяем наличие класса ошибки у поля Email")
    def is_email_error_present(self):
        # Проверяем наличие класса ошибки у поля Email
        field_class = self.get_element_attribute(self.EMAIL, "class")
        # TypeError: argument of type 'NoneType' is not a container or iterable
        # TODO: как нужно обновить - исправить проверку?
        # У нас может отсутствовать field_class и из-за этого падают тесты
        if field_class is None:
            return False

        return "field-error" in field_class or "error" in field_class