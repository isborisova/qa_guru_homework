import pytest
import allure

pytest_plugins = [
    "fixtures.browser",
    "fixtures.pages",
    "fixtures.test_data",
]


# Модификаторы: Динамическое поведение тестов (pytest_addoption и pytest_configure)
# pytest_addoption: Регистрирует аргументы командной строки с помощью метода addoption (аналогично библиотеке argparse).
def pytest_addoption(parser):
    # Добавляем --env в терминал с дефолтным значением 'dev'
    parser.addoption(
        "--env",
        action="store",
        default="dev",
        help="environment to run tests against: dev, staging, prod"
    )


# pytest_configure: Позволяет считать переданные аргументы, загрузить начальную конфигурацию или зарегистрировать глобальные переменные/плагины.
def pytest_configure(config):
    # Доступ к спарсенным аргументам
    env = config.getoption("--env")
    # Можно сохранить параметры в config для дальнейшего использования
    config.env = env
    print(f"\nЗапуск тестов в среде: {env}")



# Перехватчики и жизненный цикл тестов (pytest_runtest_makereport)
# Жизненный цикл выполнения конкретного теста состоит из трех обязательных фаз: setup, call (сам тест) и teardown.

# pytest_runtest_makereport: Хук, который вызывается в каждой фазе и возвращает объект TestReport.
# Через него можно перехватить результат, прикрепить метаданные (например, скриншоты для Selenium/Playwright при падении) или изменить логику.
# hookwrapper=True: Специальный декоратор, позволяющий выполнить код до и после того, как стандартный код pytest выполнит этот хук.

# В этом примере перехватывается этап завершения фазы call.
# сли тест упал (report.failed), можно получить ошибку и сгенерировать статус отчета
@pytest.hookimpl(hookwrapper=True)
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        print(f"\n[ОШИБКА] Тест {report.nodeid} провалился!")
        print(f"Причина: {call.excinfo}")

        driver = item.funcargs.get("driver")

        if driver is not None:
            allure.attach(
                driver.get_screenshot_as_png(),
                name="Скриншот при падении теста",
                attachment_type=allure.attachment_type.PNG
            )