import time
import pytest


# ==============================================================================
# 4. ТЕСТОВЫЙ СЦЕНАРИЙ (Бизнес-логика проверки)
# ==============================================================================

@pytest.mark.parametrize(
    "first_name, last_name, email, gender, mobile, "
    "year, month, day, expected_date, hobbies, expected_hobbies",
    [
        (
            "Ivan", "Ivanov", "ivanov@university.edu",
            "Male", "1234567890",
            "2000", "January", "15", "15 Jan 2000",
            ["Sports", "Music"], "Sports, Music"
        ),
        (
            "Anna", "Petrova", "anna@university.edu",
            "Female", "9876543210",
            "1998", "March", "20", "20 Mar 1998",
            ["Reading"], "Reading"
        )
    ],
    ids=["male_student", "female_student"]
)
def test_student_registration_form_max_capabilities(
    registration_page_pf, temp_test_file,
    first_name, last_name, email, gender, mobile,
    year, month, day, expected_date, hobbies, expected_hobbies
):
    """
    Комплексный тест, валидирующий сквозной сценарий заполнения формы
    и корректность отображения данных в результирующем модальном окне.
    """

    # Подготовка тестового файла для демонстрации Upload функционала
    abs_file_path, test_filename = temp_test_file

    # Инициализация POM-класса страницы
    registration_page_pf.open_url(
        "https://qa-guru.github.io/one-page-form/automation-practice-form.html"
    )

    # Выполнение цепочки бизнес-действий
    registration_page_pf.fill_personal_info(
        first_name=first_name,
        last_name=last_name,
        email=email,
        gender=gender,
        mobile=mobile
    )

    # TODO: Дописать этот тест;

    # Метод fill_form() сделан, по аналогии есть решение для решения без PF.
    # Оставлю отдельные вызовы в тесте для наглядности
    # Но при необходимости нужно будет просто заменить блок заполнения формы на один
    # проверка решения производилась, и позволила меня откатить обратно к старому решению

    # постараться использовать как можно больше возможностей библиотеки selenium-page-factory, максимум методов из расширения \ wrapper-а класса WebElement;
    # добавить параметризацию DONE

    registration_page_pf.select_date_of_birth(
        year=year,
        month=month,
        day=day
    )

    registration_page_pf.enter_subjects(
        subjects=["Maths", "Computer Science"]
    )

    registration_page_pf.select_hobbies(hobbies=hobbies)

    registration_page_pf.upload_file(file_path=abs_file_path)

    registration_page_pf.fill_address_and_location(
        address="123 University Avenue, Tomsk, Russia ;)",
        state="NCR",
        city="Delhi"
    )

    registration_page_pf.submit_form()

    time.sleep(3)

    # Стадия верификации (Assertions) полученных результатов
    actual_results = registration_page_pf.get_modal_results()
    print(repr(actual_results))

    # Точечные жесткие проверки ключевых полей формы согласно ТЗ
    assert actual_results.get("Student Name") == f"{first_name} {last_name}", (
        f"Ожидалось имя '{first_name} {last_name}', "
        f"получено: {actual_results.get('Student Name')}"
    )
    assert actual_results.get("Student Email") == email
    assert actual_results.get("Gender") == gender
    assert actual_results.get("Mobile") == mobile
    assert actual_results.get("Date of Birth") == expected_date
    assert actual_results.get("Subjects") == "Maths, Computer Science"
    assert actual_results.get("Hobbies") == expected_hobbies
    assert actual_results.get("Picture") == test_filename
    assert actual_results.get("Address") == "123 University Avenue, Tomsk, Russia ;)"
    assert actual_results.get("State and City") == "NCR Delhi"