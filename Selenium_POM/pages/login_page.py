from pages.base_page import BasePage
from selenium.webdriver.common.by import By
import allure


class LoginPage(BasePage):
    URL = "https://qa-guru.github.io/one-page-form/login.html"

    LOGIN = (By.CSS_SELECTOR, "#login-input")
    PASSWORD = (By.CSS_SELECTOR, "#password-input")
    LOGIN_BUTTON = (By.CSS_SELECTOR, "#submit-button")

    WELCOME_MESSAGE = (By.ID, "welcome-message")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "#error-message")

    def open_mine_url(self):
        with allure.step("Переходим на страницу логина"):
            self.open_url(self.URL)

    def input_login(self, login: str):
        with allure.step("Вводим логин"):
            self.input_text(self.LOGIN, login)

    def input_password(self, password: str):
        with allure.step("Вводим пароль"):
            self.input_text(self.PASSWORD, password)

    def login(self, login: str, password: str):
        self.input_login(login)
        self.input_password(password)
        self.click_login_button()

    def click_login_button(self):
        with allure.step("Нажимаем кнопку входа"):
            self.click_element(self.LOGIN_BUTTON)

    def get_error_message(self, error_text: str) -> bool:
        with allure.step("Проверяем валидационное сообщение"):
            return self.wait_for_element_text(self.ERROR_MESSAGE, error_text)

    def get_welcome_message(self, welcome_text: str) -> bool:
        with allure.step("Проверяем приветственное сообщение"):
            return self.wait_for_element_text(self.WELCOME_MESSAGE, welcome_text)
