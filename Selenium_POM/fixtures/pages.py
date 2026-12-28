import pytest
from pages.login_page import LoginPage
from pages.text_box_page import TextBoxPage
from pages.registration_page import RegistrationPage
from page_factory.text_box_page_pf import TextBoxPage as TextBoxPagePF
from page_factory.registration_page_pf import AutomationPracticeFormPage as RegistrationPagePF


@pytest.fixture(scope="function")
def login_page(driver):
    return LoginPage(driver)


@pytest.fixture(scope="function")
def text_box_page(driver):
    return TextBoxPage(driver)


@pytest.fixture(scope="function")
def text_box_page_pf(driver):
    return TextBoxPagePF(driver)


@pytest.fixture(scope="function")
def registration_page_pf(driver):
    return RegistrationPagePF(driver)


@pytest.fixture(scope="function")
def registration_page(driver):
    return RegistrationPage(driver)