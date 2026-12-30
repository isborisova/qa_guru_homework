from random import randint
import pytest
import allure



@allure.label("owner", "Borisova")
@allure.epic("Страница регистрации студентов")
@allure.feature("Регистрация студента")
@pytest.mark.student_registration
class TestStudentRegistration:
    @allure.story("Отправка формы")
    @allure.title("Отправка формы с обязательными полями")
    @allure.description("Форма с обязательными заполненными полями успешно отправляется")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.smoke
    def test_positive_required_fields(self, registration_page):
        first_name = "Avtomat"
        last_name = "Avtomatov"
        number = str(randint(9000000000, 9999999999))
        gender = "Male"

        registration_page.open_mine_url()
        registration_page.close_banner()
        registration_page.fill_required_fields(first_name, last_name, number, gender)
        registration_page.scroll_to_footer()
        registration_page.click_submit_button()
        registration_page.get_result_form()

        result_text = registration_page.get_result_form()

        allure.attach(
            result_text,
            name="Результат регистрации студента",
            attachment_type=allure.attachment_type.TEXT
        )

        with allure.step("Проверяем корректность отображения главных полей"):
            assert first_name in result_text, f"Имя '{first_name}' не найдено!"
            assert last_name in result_text, f"Фамилия '{last_name}' не найдена!"
            assert str(number) in result_text, f"Номер '{number}' не найден!"
            assert gender in result_text, f"Пол '{gender}' не найден!"

    @pytest.mark.integration
    @allure.story("Изменение данных")
    @allure.title("Изменение чекбокса гендера")
    @allure.description("Форма дает переставить чекбокс")
    @allure.severity(allure.severity_level.NORMAL)
    def test_change_gender(self, registration_page):
        first_name = "Avtomat"
        last_name = "Avtomatov"
        number = str(randint(9000000000, 9999999999))
        gender = "Male"
        gender_another = "Female"

        registration_page.open_mine_url()
        registration_page.close_banner()
        registration_page.fill_required_fields(first_name, last_name, number, gender)
        registration_page.fill_required_fields(gender=gender_another)
        registration_page.scroll_to_footer()
        registration_page.click_submit_button()
        registration_page.get_result_form()

        result = registration_page.get_result_form()

        with allure.step("Проверяем, что пол сменился"):
            assert gender not in result, f"Предыдущий пол '{gender}' сохранился!"
            assert gender_another in result, f"Пол '{gender_another}' не найден!"

    @pytest.mark.integration
    @allure.story("Изменение данных")
    @allure.title("Изменение хобби")
    @allure.description("Форма дает перевыбрать хобби")
    @allure.severity(allure.severity_level.NORMAL)
    def test_unselect_hobby(self, registration_page):
        first_name = "Avtomat"
        last_name = "Avtomatov"
        number = str(randint(9000000000, 9999999999))
        gender = "Female"
        hobbies_list = ["Sports", "Reading"]
        new_hobbies_list = ["Sports", "Music"]

        registration_page.open_mine_url()
        registration_page.close_banner()
        registration_page.fill_required_fields(first_name, last_name, number, gender)
        registration_page.scroll_to_footer()
        registration_page.select_hobbies(hobbies_list)
        registration_page.select_hobbies(hobbies_list)
        registration_page.select_hobbies(new_hobbies_list)
        registration_page.click_submit_button()

        result = registration_page.get_result_form()

        with allure.step("Проверяем, что новые хобби применились"):
            assert "Reading" not in result, "Хобби Reading осталось выбранным!"
            assert "Sports" in result, "Хобби Sports не найдено!"
            assert "Music" in result, "Хобби Music не найдено!"

    @allure.story("Отправка формы")
    @allure.title("Отправка формы со всеми полями")
    @allure.description("Форма со всеми заполненными полями успешно отправляется")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.integration
    def test_positive_all_fields(self, registration_page, temp_test_file):
        file_path, file_name = temp_test_file

        first_name = "Avtomat"
        last_name = "Avtomatov"
        email = "avtomat@guru.com"
        number = str(randint(9000000000, 9999999999))
        gender = "Female"
        day, month, year = 1, 2, 1990
        subjects_list = ["Maths", "Physics", "Chemistry"]
        hobbies_list = ["Sports", "Reading"]
        current_address = "Vremenniy address"
        state_name = "Uttar Pradesh"
        city_name = "Lucknow"

        registration_page.open_mine_url()
        registration_page.close_banner()
        registration_page.fill_required_fields(first_name, last_name, number, gender)
        registration_page.input_email(email)
        registration_page.scroll_to_footer()
        registration_page.select_date_of_birth(day, month, year)
        expected_subjects = registration_page.input_subjects(subjects_list)
        expected_hobbies = registration_page.select_hobbies(hobbies_list)
        registration_page.upload_picture(file_path)
        registration_page.input_current_address(current_address)
        registration_page.select_state(state_name)
        registration_page.select_city(city_name)
        registration_page.click_submit_button()
        registration_page.get_result_form()

        result_text = registration_page.get_result_form()
        expected_date = registration_page.get_expected_birth_date_text(day, month, year)

        with allure.step("Проверяем корректность отображения всех полей"):
            assert first_name in result_text, f"Имя '{first_name}' не найдено!"
            assert last_name in result_text, f"Фимилия '{last_name}' не найдена!"
            assert email in result_text, f"Почта '{email}' не найдена!"
            assert number in result_text, f"Номер '{number}' не найден!"
            assert gender in result_text, f"Пол '{gender}' не найден!"
            assert expected_date in result_text, f"Дата рождения '{expected_date}' не найдена!"
            assert expected_subjects in result_text, f"Предметы '{expected_subjects}' не найдены!"
            assert expected_hobbies in result_text, f"Хобби '{expected_hobbies}' не найдены!"
            assert file_name in result_text, f"Файл '{file_name}' не найден!"
            assert current_address in result_text, f"Адрес '{current_address}' не найден!"
            assert state_name in result_text, f"Штат '{state_name}' не найден!"
            assert city_name in result_text, f"Город '{city_name}' не найден!"

    @allure.story("Валидация полей")
    @allure.title("Валидация обязательных полей")
    @allure.description("Проверка валидации обязательных полей")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.integration
    @pytest.mark.parametrize("first_name, last_name, number, gender, error_message", [
        ("", "Avtomatov", str(randint(9000000000, 9999999999)), "Male",
         "Please fill required fields and enter a valid 10-digit mobile number."),

        ("Ю", "", str(randint(9000000000, 9999999999)), "Male",
         "Please fill required fields and enter a valid 10-digit mobile number."),

        ("Ю", "Буква", str(randint(9000000000, 9999999999)), None,
         "Please fill required fields and enter a valid 10-digit mobile number."),

        ("Ю", "Буква", "912345678", "Male",
        "Please fill required fields and enter a valid 10-digit mobile number."),

        ("Ю", "Я", None, "Male",
         "Please fill required fields and enter a valid 10-digit mobile number.")
    ])
    def test_invalid_required_fields(
            self, registration_page, first_name, last_name,
            number, gender, error_message):

        registration_page.open_mine_url()
        registration_page.close_banner()
        registration_page.fill_required_fields(
            first_name, last_name, number, gender
        )
        registration_page.scroll_to_footer()
        registration_page.click_submit_button()

        actual_error = registration_page.get_error_message()

        with allure.step("Проверяем корректность отображения ошибки"):
            assert error_message in actual_error
