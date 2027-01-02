import pytest
import allure


@allure.label("owner", "Borisova")
@allure.epic("Страница логина")
@allure.feature("Авторизация")
@pytest.mark.login
class TestLoginPage:
    @pytest.mark.smoke
    @pytest.mark.parametrize(
        "driver", ["chrome", "firefox"], indirect=True
    )
    @allure.story("Успешный логин")
    @allure.title("Проверка успешного логина")
    @allure.description("Подходящие логин и пароль авторизуют")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_positive_login(self, login_page):
        login_page.open_mine_url()
        login_page.login("user1", "password1")

        with allure.step("Проверяем успешную авторизацию"):
            assert login_page.get_welcome_message("Welcome, user1!")

    @allure.tag("regress")
    @allure.story("Неуспешный логин")
    @allure.title("Авторизация с пустым логином и паролем")
    @allure.description("Нельзя авторизоваться с пустым логином и паролем")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.smoke
    def test_empty_fields(self, login_page):
        login_page.open_mine_url()
        login_page.login("", "")

        with allure.step("Проверяем, что попытка авторизации неупешна"):
            assert login_page.get_error_message("Login and password are required (minimum 3 and 6 characters)")

    @allure.tag("regress")
    @allure.story("Неуспешный логин")
    @allure.title("Авторизация с неверным логином или паролем")
    @allure.description("Нельзя авторизоваться с логином/паролем, которые некорректны")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.integration
    @pytest.mark.parametrize("login, password", [
        ("biba", "password1"),
     ("user1", "bobaba"),
        ("user1", "password"),
        ("bib", "bibibi")
    ])
    def test_incorrect_data(self, login_page, login, password):
        login_page.open_mine_url()
        login_page.login(login, password)

        with allure.step("Проверяем, что попытка авторизации неупешна"):
            assert login_page.get_error_message("Wrong login or password")

    @allure.tag("regress")
    @allure.story("Неуспешный логин")
    @allure.title("Наподходящий по форме пароль")
    @allure.description("Под каждую ситуацию пароля корректное валидационное сообщение")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.smoke
    @pytest.mark.parametrize("login, password, expected_error", [
     ("Avtomat@mail.ru", "12345", "Password must be at least 6 characters"),
        ("!QAZ2wsx", "", "Password is required (minimum 6 characters)")
    ])
    def test_invalid_password(self, login_page, login, password, expected_error):
        login_page.open_mine_url()
        login_page.login(login, password)

        with allure.step("Проверяем, что попытка авторизации неупешна"):
            assert login_page.get_error_message(expected_error)

    @allure.tag("regress")
    @allure.story("Неуспешный логин")
    @allure.title("Наподходящий по форме логин")
    @allure.description("Под каждую ситуацию логина корректное валидационное сообщение")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.smoke
    @pytest.mark.parametrize("login, password, expected_error", [
        ("Av", "123456", "Login must be at least 3 characters"),
        ("", "1qaz@WSX", "Login is required (minimum 3 characters)")
    ])
    def test_invalid_login(self, login_page, login, password, expected_error):
        login_page.open_mine_url()
        login_page.login(login, password)

        with allure.step("Проверяем, что попытка авторизации неупешна"):
            assert login_page.get_error_message(expected_error)
