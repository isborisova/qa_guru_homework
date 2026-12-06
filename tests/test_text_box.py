import pytest
import time

# TODO: Запустить все тесты без использования PageFactory и с использованием, сравнить количество пройденных и падений, сравнить ошибки при падениях
# Done. 4 ошибки в этом проекте и 15 ошибок в PageFactory
# TODO: Если количество падений разное - найти ответ почему? ну или задать вопрос сперва Алексу, а потом и лектору :)
# Для PageFactory я почитала про её особую капризность. Если нет элемента сразу - падает в ошибку
# Хотя код с ней правда чище. Наверное, надо использовать явные ожидания

# 1. Создание виртуального окружения
#python -m venv venv

# 1.5 Если не отработал пункт 2 под Windows
# PowerShell: Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

# 2. Активация (Для Windows)
#venv\Scripts\activate
# 2. Активация (Для macOS/Linux)
#source venv/bin/activate

# 3. Установка зависимостей
#pip install -r requirements.txt

# 4. Запуск всех тестов
#pytest -v test_text_box_pf.py

# 4. Запуск конкретного параметризованного метода (TestSuite)
#pytest -v test_text_box_pf.py::test_empty_form_submission

# 4. Запуск конкретного тест-кейса из параметризованного набора
#pytest test_text_box_pf.py::test_positive_form_submission[John Doe-john@example.com-123 Elm St-456 Oak St] -v

# TODO: как улучшить проверки в существующих тестах с предлагаемыми данными?
# Улучшила историю с пробелами
# Для второй проверки ввела нормализацию
# Исправила ошибку с невалидным email

# --- 1. Позитивные сценарии (Валидные данные) ---
@pytest.mark.parametrize("name, email, cur_addr, perm_addr", [
    ("John Doe", "john@example.com", "123 Elm St", "456 Oak St"),                      # Стандартный кейс
    ("Иван Иванов", "ivan@mail.ru", "ул. Ленина, д. 1", "ул. Пушкина, д. 2"),          # Кириллица
    ("A", "a@b.cc", "B", "C"),                                                         # Минимальная длина строк
    ("Name-With Dash", "dash@email.co.uk", "Addr 1/2", "Addr 3 & 4"),                  # Спецсимволы в полях
    ("   John   ", "spaces@test.com", "  Street 1  ", "  Street 2  "),                 # Строки с пробелами
])
def test_positive_form_submission(text_box_page, name, email, cur_addr, perm_addr):
    #page = TextBoxPage(driver).open() # TODO: Мы еще поговорим о таком варианте реализации

    # text_box_page.open()
    # text_box_page.fill_form(name, email, cur_addr, perm_addr)
    # text_box_page.submit()
    # output = text_box_page.get_output_data()

    # TODO: Мы еще поговорим о таком варианте реализации
    # Fluent Interface Impl:
    # output = text_box_page.open().fill_form(name, email, cur_addr, perm_addr).submit().get_output_data()

    # Fluent Interface Impl (Java, C#, C++ style):
    output = (
        text_box_page.open()
        .fill_form(name, email, cur_addr, perm_addr)
        .submit()
        .get_output_data()
    )

    time.sleep(3) # tmp solution

    assert output is not None, "Блок с результатами не отобразился"

    # Если введем 2 пробела в адресе, output их схлопывает
    assert output["name"] == " ".join(name.split())
    assert output["email"] == email.strip()
    assert output["cur_addr"] == " ".join(cur_addr.split())
    assert output["perm_addr"] == " ".join(perm_addr.split())


# --- 2. Частичное заполнение обязательных/необязательных полей ---
@pytest.mark.parametrize("name, email, cur_addr, perm_addr", [
    ("Only Name", "", "", ""),
    ("", "only@email.com", "", ""),
    ("", "", "Only Current Address", ""),
    ("", "", "", "Only Permanent Address"),
    ("Name & Email", "name_email@test.com", "", ""),
])
def test_partial_form_submission(text_box_page, name, email, cur_addr, perm_addr):
    text_box_page.open()
    text_box_page.fill_form(name, email, cur_addr, perm_addr)
    text_box_page.submit()
    output = text_box_page.get_output_data()

    time.sleep(3) # tmp solution

    assert output is not None, "Форма должна отправляться при частичном заполнении"
    if name: assert output["name"] == " ".join(name.split())
    if email: assert output["email"] == email.strip()
    if cur_addr: assert output["cur_addr"] == " ".join(cur_addr.split())
    if perm_addr: assert output["perm_addr"] == " ".join(perm_addr.split())


# --- 3. Негативные сценарии (Невалидный Email) ---
# Там, где нужно обратить внимание, тесты должны падать, но не падают: баг на страничке
@pytest.mark.parametrize("invalid_email", [
    "plainaddress",          # Нет собаки и домена
    "@no-local-part.com",    # Нет имени пользователя
    "john.doe@com",          # Нет доменной зоны верхнего уровня - TODO: обратите особое внимание
    "john@missing-dot",      # Нет точки в домене - TODO: обратите особое внимание
    "john@@example.com",     # Две собаки
    "john@example..com",     # Две точки подряд
])
def test_invalid_email_validation(text_box_page, invalid_email):
    text_box_page.open()
    text_box_page.fill_form(name="Test", email=invalid_email)
    text_box_page.submit()
    
    # Ожидаем, что блок вывода не появился ИЛИ поле подсвечено ошибкой
    # Тут переписано
    output = text_box_page.get_output_data()

    time.sleep(3) # tmp solution

    assert output is None or text_box_page.is_email_error_present(), f"Email '{invalid_email}' не должен быть принят системой"


# --- 4. Граничные значения и нагрузка на длину полей (Длинные строки) ---
@pytest.mark.parametrize("field_type, long_string", [
    ("name", "A" * 1000),                             # Экстремально длинное имя
    ("email", f"{'b' * 64}@example.com"),             # Максимальная длина локальной части email
    ("cur_addr", "Current " * 200),                   # Длинный адрес (проверка на переполнение)
    ("perm_addr", "Permanent " * 200)                 # Длинный адрес
])
def test_long_input_fields(text_box_page, field_type, long_string):
    
    # TODO: условные операторы в тесте, как можно от них избавиться и станет ли от этого понятнее решение?
    # Можно сделать распаковку словаря вроде конструкции page.fill_form(**{field_type: long_string})
    # Но, кмк, это непонятно, я больше за elif
    text_box_page.open()
    if field_type == "name": text_box_page.fill_form(name=long_string)
    elif field_type == "email": text_box_page.fill_form(email=long_string)
    elif field_type == "cur_addr": text_box_page.fill_form(cur_addr=long_string)
    elif field_type == "perm_addr": text_box_page.fill_form(perm_addr=long_string)
        
    text_box_page.submit()
    output = text_box_page.get_output_data()

    time.sleep(3) # tmp solution

    assert output is not None, f"Форма не справилась с длинной строкой в поле {field_type}"


# --- 5. Безопасность и спец-инъекции (XSS, SQLi, Эмодзи) ---
@pytest.mark.parametrize("security_payload", [
    "<script>alert('xss')</script>",                 # Базовый XSS скрипт - TODO: нашли и исправили ошибку?
    # <script>alert('xss') - вводим вот это и ломаем output для следующих полей
    "1' OR '1'='1",                                  # Базовая SQL-инъекция
    ":):):):))))::;)",                               # Суррогатные пары (Эмодзи)
    "<div>HTML injection</div>"                      # Теги верстки - нашли ошибку? - TODO: нашли и исправили ошибку?
    # добавит как заголовок дальше в output
])
def test_security_and_special_inputs(text_box_page, security_payload):
    # Заполняем все поля потенциально опасным контентом
    text_box_page.open()
    text_box_page.fill_form(name=security_payload, cur_addr=security_payload, perm_addr=security_payload)
    text_box_page.submit()
    output = text_box_page.get_output_data()

    time.sleep(3) # tmp solution

    assert output is not None, "Форма упала при вводе спецсимволов/инъекций"

    if "<" in security_payload:
        # Сайт вырежет теги или сделает как-то красиво, но ломаться не будет
        assert output["name"] != "", \
            f"Верстка ломается, заводите багулю"
    else:
        # Если преобразование в текст - это ок, но тут я не добавляла split
        assert output["name"] == security_payload

# --- 6. Повторное заполнение отдает в Output верное значение ---
@pytest.mark.parametrize("name, email, cur_addr, perm_addr", [
    ("Biba", "name_email@test.com", "", "")
])
def test_repeated_field_input(text_box_page, name, email, cur_addr, perm_addr):
    text_box_page.open()
    text_box_page.fill_form(name, email, cur_addr, perm_addr)
    text_box_page.fill_form(name="Boba")
    text_box_page.submit()
    output = text_box_page.get_output_data()

    assert output["name"] == "Boba"
    assert output["email"] == email.strip()

def test_empty_form_submission(text_box_page):
    text_box_page.open()
    text_box_page.submit()
    output = text_box_page.get_output_data()

    time.sleep(3) # tmp solution

    # Зависит от требований: либо форма не отправляется (None), либо пустые строки
    if output is not None:
        assert output["name"] == ""
        assert output["email"] == ""
