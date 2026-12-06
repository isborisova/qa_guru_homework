import pytest

def test_positive_login(login_page):
    login_page.open_mine_url()
    login_page.login("user1", "password1")

    assert login_page.get_welcome_message("Welcome, user1!")

def test_empty_fields(login_page):
    login_page.open_mine_url()
    login_page.login("", "")

    assert login_page.get_error_message("Login and password are required (minimum 3 and 6 characters)")

@pytest.mark.parametrize("login, password", [
    ("biba", "password1"),
    ("user1", "bobaba"),
    ("user1", "password"),
    ("bib", "bibibi")
])
def test_incorrect_data(login_page, login, password):
    login_page.open_mine_url()
    login_page.login(login, password)

    assert login_page.get_error_message("Wrong login or password")

@pytest.mark.parametrize("login, password, expected_error", [
    ("Avtomat@mail.ru", "12345", "Password must be at least 6 characters"),
    ("!QAZ2wsx", "", "Password is required (minimum 6 characters)")
])
def test_invalid_password(login_page, login, password, expected_error):
    login_page.open_mine_url()
    login_page.login(login, password)

    assert login_page.get_error_message(expected_error)

@pytest.mark.parametrize("login, password, expected_error", [
    ("Av", "123456", "Login must be at least 3 characters"),
    ("", "1qaz@WSX", "Login is required (minimum 3 characters)")
])
def test_invalid_login(login_page, login, password, expected_error):
    login_page.open_mine_url()
    login_page.login(login, password)

    assert login_page.get_error_message(expected_error)
