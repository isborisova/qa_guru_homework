import pytest
import time
import allure
import json

@allure.label("owner", "Borisova")
@allure.epic("Страница TextBox")
@allure.feature("Заполнение текстовой формы")
@pytest.mark.text_box
class TestTextBox:
    # --- 1. Позитивные сценарии (Валидные данные) ---
    @allure.story("Отправка формы")
    @allure.title("Отправка формы со всеми заполненными полями")
    @allure.description("Фома со всеми заполненными полями успешно заполняется")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.smoke
    @pytest.mark.parametrize("name, email, cur_addr, perm_addr", [
        ("John Doe", "john@example.com", "123 Elm St", "456 Oak St"),  # Стандартный кейс
        ("Иван Иванов", "ivan@mail.ru", "ул. Ленина, д. 1", "ул. Пушкина, д. 2"),  # Кириллица
        ("A", "a@b.cc", "B", "C"),  # Минимальная длина строк
        ("Name-With Dash", "dash@email.co.uk", "Addr 1/2", "Addr 3 & 4"),  # Спецсимволы в полях
        ("   John   ", "spaces@test.com", "  Street 1  ", "  Street 2  "),  # Строки с пробелами
    ])
    def test_positive_form_submission(self, text_box_page, name, email, cur_addr, perm_addr):

        # Fluent Interface Impl (Java, C#, C++ style):
        output = (
            text_box_page.open()
            .fill_form(name, email, cur_addr, perm_addr)
            .submit()
            .get_output_data()
        )

        allure.attach(
            json.dumps(output, ensure_ascii=False, indent=4),
            name="Результат заполнения формы",
            attachment_type=allure.attachment_type.JSON
        )

        time.sleep(3)  # tmp solution

        with allure.step("Проверяем корректность отображения данных"):
            assert output is not None, "Блок с результатами не отобразился"

            # Если введем 2 пробела в адресе, output их схлопывает
            assert output["name"] == " ".join(name.split())
            assert output["email"] == email.strip()
            assert output["cur_addr"] == " ".join(cur_addr.split())
            assert output["perm_addr"] == " ".join(perm_addr.split())

    # --- 2. Частичное заполнение обязательных/необязательных полей ---
    @allure.story("Отправка формы")
    @allure.title("Отправка формы с частично заполненными полями")
    @allure.description("Форма должна отправляться при частичном заполнении")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.smoke
    @pytest.mark.parametrize("name, email, cur_addr, perm_addr", [
        ("Only Name", "", "", ""),
        ("", "only@email.com", "", ""),
        ("", "", "Only Current Address", ""),
        ("", "", "", "Only Permanent Address"),
        ("Name & Email", "name_email@test.com", "", ""),
    ])
    def test_partial_form_submission(self, text_box_page, name, email, cur_addr, perm_addr):
        text_box_page.open()
        text_box_page.fill_form(name, email, cur_addr, perm_addr)
        text_box_page.submit()
        output = text_box_page.get_output_data()

        time.sleep(3)  # tmp solution

        with allure.step("Проверяем корректность отображения данных при частичном вводе"):
            assert output is not None, "Форма должна отправляться при частичном заполнении"
            if name: assert output["name"] == " ".join(name.split())
            if email: assert output["email"] == email.strip()
            if cur_addr: assert output["cur_addr"] == " ".join(cur_addr.split())
            if perm_addr: assert output["perm_addr"] == " ".join(perm_addr.split())

    # --- 3. Негативные сценарии (Невалидный Email) ---
    @allure.story("Валидация полей")
    @allure.title("Невалидный email")
    @allure.description("Система не принимает невалидный email")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.integration
    @pytest.mark.parametrize("invalid_email", [
        "plainaddress",  # Нет собаки и домена
        "@no-local-part.com",  # Нет имени пользователя
        pytest.param(
            "john.doe@com",
            marks=pytest.mark.xfail(
                reason="Система принимает невалидный email",
                strict=True
            )
        ),  # Нет доменной зоны верхнего уровня
        pytest.param(
            "john@missing-dot",
            marks=pytest.mark.xfail(
                reason="Система принимает невалидный email",
                strict=True
            )
        ),  # Нет точки в домене
        "john@@example.com",  # Две собаки
        "john@example..com",  # Две точки подряд
    ])
    def test_invalid_email_validation(self, text_box_page, invalid_email):
        text_box_page.open()
        text_box_page.fill_form(name="Test", email=invalid_email)
        text_box_page.submit()
        output = text_box_page.get_output_data()

        time.sleep(3)  # tmp solution

        with allure.step("Проверяем, что email не должен быть принят системой"):
            assert output is None or text_box_page.is_email_error_present(), f"Email '{invalid_email}' не должен быть принят системой"

    # --- 4. Граничные значения и нагрузка на длину полей (Длинные строки) ---
    @allure.story("Граничные значения")
    @allure.title("Проверка границ полей и переполнения полей")
    @allure.description("Проверяем граничные значения и переполнение полей")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.integration
    @pytest.mark.parametrize("field_type, long_string", [
        ("name", "A" * 1000),  # Экстремально длинное имя
        ("email", f"{'b' * 64}@example.com"),  # Максимальная длина локальной части email
        ("cur_addr", "Current " * 200),  # Длинный адрес (проверка на переполнение)
        ("perm_addr", "Permanent " * 200)  # Длинный адрес
    ])
    def test_long_input_fields(self, text_box_page, field_type, long_string):
        text_box_page.open()
        if field_type == "name":
            text_box_page.fill_form(name=long_string)
        elif field_type == "email":
            text_box_page.fill_form(email=long_string)
        elif field_type == "cur_addr":
            text_box_page.fill_form(cur_addr=long_string)
        elif field_type == "perm_addr":
            text_box_page.fill_form(perm_addr=long_string)

        text_box_page.submit()
        output = text_box_page.get_output_data()

        time.sleep(3)  # tmp solution

        with allure.step("Проверяем длинные значения в полях"):
            assert output is not None, f"Форма не справилась с длинной строкой в поле {field_type}"

    # --- 5. Безопасность и спец-инъекции (XSS, SQLi, Эмодзи) ---
    @allure.story("Безопасность")
    @allure.title("Проверка безопасности и спец-инъекций")
    @allure.description("Пытаемся сломать форму по-всякому")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.integration
    @pytest.mark.parametrize("security_payload", [
        pytest.param(
            "<script>alert('xss')</script>",
            marks=pytest.mark.xfail(
                reason="Верстка едет",
                strict=True
            )
        ),  # Базовый XSS скрипт
        # <script>alert('xss') - вводим вот это и ломаем output для следующих полей
        "1' OR '1'='1",  # Базовая SQL-инъекция
        ":):):):))))::;)",  # Суррогатные пары (Эмодзи)
        pytest.param(
            "<div>HTML injection</div>",
            marks=pytest.mark.xfail(
                reason="Верстка едет",
                strict=True
            )
        )  # Теги верстки
    ])
    def test_security_and_special_inputs(self, text_box_page, security_payload):
        # Заполняем все поля потенциально опасным контентом
        text_box_page.open()
        text_box_page.fill_form(name=security_payload, cur_addr=security_payload, perm_addr=security_payload)
        text_box_page.submit()
        output = text_box_page.get_output_data()

        time.sleep(3)  # tmp solution

        with allure.step("Проверяем, как ведет себя форма при вводе спецсимволов/инъекций"):
            assert output is not None, "Форма упала при вводе спецсимволов/инъекций"

            if "<" in security_payload:
                # Сайт вырежет теги или сделает как-то красиво, но ломаться не будет
                assert output["name"] != "", \
                    f"Верстка ломается, заводите багулю"
            else:
                # Если преобразование в текст - это ок, но тут я не добавляла split
                assert output["name"] == security_payload

    # --- 6. Повторное заполнение отдает в Output верное значение ---
    @allure.story("Повторный ввод")
    @allure.title("Проверка повторного ввода в поля")
    @allure.description("Проверяем, что нет значения с предыдущего ввода")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.integration
    @pytest.mark.parametrize("name, email, cur_addr, perm_addr", [
        ("Biba", "name_email@test.com", "", "")
    ])
    def test_repeated_field_input(self, text_box_page, name, email, cur_addr, perm_addr):
        text_box_page.open()
        text_box_page.fill_form(name, email, cur_addr, perm_addr)
        text_box_page.fill_form(name="Boba")
        text_box_page.submit()
        output = text_box_page.get_output_data()

        with allure.step("Проверяем, что в аутпуте второе введенное значение"):
            assert output["name"] == "Boba"
            assert output["email"] == email.strip()

    @allure.story("Пустые поля")
    @allure.title("Проверка отправки с пустыми полями")
    @allure.description("Если поля пустые, то всё хорошо и ничего не ломается")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.smoke
    def test_empty_form_submission(self, text_box_page):
        text_box_page.open()
        text_box_page.submit()
        output = text_box_page.get_output_data()

        time.sleep(3)  # tmp solution

        with allure.step("Проверяем пустые поля в аутпуте"):
            if output is not None:
                assert output["name"] == ""
                assert output["email"] == ""
