import pytest
import allure

@pytest.fixture
def registered_keys():
    return ["Key1"]

@pytest.fixture
def register_key(registered_keys):
    def _register(key):
        registered_keys.append(key)

    yield _register
    registered_keys.clear()


@allure.step("Прислоняем ключ {key} к домофону")
def open_skud_with_key(key, registered_keys):
    access_messages = {
        True: "Входите",
        False: "Отказано"
    }
    access_granted = key in registered_keys
    return access_messages[access_granted]

def read_skud_key(key):
    wait_message = "Ожидайте"
    print(f"Считываем ключ {key}: {wait_message}")
    return wait_message

@allure.tag("regress")
@allure.label("owner", "Borisova")
@allure.epic("СКУД")
@allure.feature("Открытие двери")
@allure.story("Открытие двери с ключа")
@allure.title("Проверка наличия текста об ожидании по ключу {key}")
@allure.description("Во время сверки ключа на табло отображается надпись Ожидайте")
@allure.severity(allure.severity_level.NORMAL)
@allure.testcase("https://test.test_2", "Ссылка на тест-кейс")
@allure.link("https://dev.test.com/", name="SKUD")
@allure.issue("SKUD-123", name="Issue Tracker")
@pytest.mark.parametrize("key", ["Key1", "Key2", "Key3"])
def test_key_processing_message(key):
    message_skud = read_skud_key(key)

    allure.attach(
        message_skud,
        name="Сообщение на табло домофона",
        attachment_type=allure.attachment_type.TEXT
    )
    with allure.step("Проверяем, появилось ли сообщение"):
        assert message_skud == "Ожидайте"


@allure.tag("regress")
@allure.label("owner", "Borisova")
@allure.epic("СКУД")
@allure.feature("Открытие двери")
@allure.story("Открытие двери с ключа")
@allure.title("Проверка доступа в подъезд по ключу {key}")
@allure.description("В подъезд пускает только по привязанному ключу")
@allure.severity(allure.severity_level.CRITICAL)
@allure.testcase("https://test.test", "Ссылка на тест-кейс")
@allure.link("https://dev.test.com/", name="SKUD")
@allure.issue("SKUD-123", name="Issue Tracker")
@pytest.mark.parametrize("key, expected", [
    ("Key1", "Входите"),
    ("Key2", "Отказано"),
    ("Key3", "Отказано")
])
def test_key_skud(key, expected, registered_keys):
    actual = open_skud_with_key(key, registered_keys)
    allure.dynamic.parameter("Результат доступа", actual)
    with allure.step("Проверяем, подходит ли ключ"):
        assert actual == expected

@allure.tag("regress")
@allure.label("owner", "Borisova")
@allure.epic("СКУД")
@allure.feature("Открытие двери")
@allure.story("Открытие двери с ключа")
@allure.title("Проверка доступа по новому ключу")
@allure.description("В подъезд пускает по новому привязанному ключу")
@allure.severity(allure.severity_level.CRITICAL)
@allure.testcase("https://test.test_3", "Ссылка на тест-кейс")
@allure.link("https://dev.test.com/", name="SKUD")
@allure.issue("SKUD-123", name="Issue Tracker")
def test_new_key_access(register_key, registered_keys):
    register_key("Key4")
    assert open_skud_with_key("Key4", registered_keys) == "Входите"


@allure.story("Будущая проверка на сломанный ключ")
@pytest.mark.skip(reason="Функциональность находится в разработке")
def test_feature_in_progress(self):
    broken_key_message="Ключ сломан"
    pass

# Проверка входа по коду, которое формирует приложение - как пример будущего расширения теста
def open_skud_with_code(code):
    pass

