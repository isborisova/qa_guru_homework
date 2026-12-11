import pytest
from selenium import webdriver


@pytest.fixture(scope="function")
def driver(request):
    browser = getattr(request, "param", "chrome")

    if browser == "chrome":
        driver = webdriver.Chrome()
    elif browser == "firefox":
        driver = webdriver.Firefox()

    driver.maximize_window()
    driver.implicitly_wait(5)
    yield driver
    driver.quit()