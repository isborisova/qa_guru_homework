from selenium.webdriver.common.keys import Keys
from seleniumpagefactory.Pagefactory import PageFactory
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec


# 1. Создание виртуального окружения
# python -m venv venv

# 1.5 Если не отработал пункт 2 под Windows
# PowerShell: Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

# 2. Активация (Для Windows)
# venv\Scripts\activate
# 2. Активация (Для macOS/Linux)
# source venv/bin/activate

# 3. Установка зависимостей
# pip install -r requirements.txt

#### 1. Специфика реализации PageFactory в экосистеме Python
# В отличие от Java, где локаторы инициализируются через аннотации `@FindBy`, в Python библиотека `selenium-page-factory` реализует динамический дескриптор.
# Все локаторы описываются в словаре `locators`.
# При обращении к элементу через `self.first_name` библиотека автоматически перехватывает обращение, производит неявный поиск элемента на основе кортежа `('ID', 'firstName')` и возвращает обертку над `WebElement` с расширенными методами (`set_text()`, `click_button()`, `select_element_by_value()`).

#### 2. Работа со сложными кастомными веб-виджетами
# Современные веб-приложения практически не используют стандартные HTML-теги `<select>`. Форма QA Guru построена на базе библиотек экосистемы React (React-Select и React-DatePicker):
# Календарь (DatePicker): Вместо прямой отправки текста в текстовое поле (что часто блокируется или вызывает баги валидации), скрипт имитирует поведение реального пользователя: открывает кликом календарь, взаимодействует с селекторами месяца/года и рассчитывает XPATH для клика по точному дню.
# Кастомные селекты (State / City): Стандартный метод Selenium `.select_by_text()` здесь выбросит исключение. В коде демонстрируется обходной путь: фокус на поле ввода виджета (`state_input`), отправка текста и программная посылка клавиши `Keys.ENTER` для срабатывания триггеров фреймворка React.

#### 3. Безопасное взаимодействие через JavaScript Execution
# При автоматизации реальных интерфейсов элементы часто перекрываются плавающими баннерами, футерами или сторонней рекламой, что вызывает ошибку `ElementClickInterceptedException`.
# Метод `page.submit_form()` демонстрирует использование инъекции JavaScript: `self.driver.execute_script("arguments[0].click();", self.submit_button)`. Это позволяет инициировать событие отправки формы в обход физических ограничений графического слоя браузера.

#### 4. Парсинг табличных структур (Data Extraction)
# Метод `get_modal_results` обучает конвертировать сырой HTML-код структуры таблицы (`<table> -> <tbody> -> <tr> -> <td>`) в стандартные структуры данных Python (словари `dict`). Это закладывает базу для написания гибких и поддерживаемых ассертов (проверок) без жесткой привязки к индексам элементов.

# ==============================================================================
# 2. БАЗОВЫЙ КЛАСС СТРАНИЦЫ (Интеграция PageFactory)
# ==============================================================================
class BasePage(PageFactory):
    """Абстрактный класс для расширения возможностей стандартной PageFactory."""

    def __init__(self, driver):
        self.driver = driver
        self.timeout = 10  # Явное ожидание (Explicit Wait) по умолчанию для PageFactory

    def open_url(self, url: str):
        self.driver.get(url)


# ==============================================================================
# 3. КЛАСС СТРАНИЦЫ ФОРМЫ (Реализация паттерна PageFactory)
# ==============================================================================
class AutomationPracticeFormPage(BasePage):
    """
    Класс страницы формы. Демонстрирует декларативное описание локаторов
    и инкапсуляцию сложного взаимодействия с веб-элементами.
    """

    def __init__(self, driver):
        super().__init__(driver)

        # Декларативная мапа локаторов (Специфика паттерна PageFactory в Python)
        # Формат: 'название_элемента': (тип_локатора, 'значение_локатора')
        # NOTE: обратите внимание - инициализация вне конструктора, реальная работа по первому обращению (lazy initizalization)

    locators = {
        'first_name': ('ID', 'firstName'),
        'last_name': ('ID', 'lastName'),
        'user_email': ('ID', 'userEmail'),

        'banner_button': ('XPATH', "//div[@id='fixedban']//button[@aria-label='Close']"),

        # Радиокнопки выбора пола (локаторы на кликабельные label)
        'gender_male': ('XPATH', "//label[@for='gender-radio-1']"),
        'gender_female': ('XPATH', "//label[@for='gender-radio-2']"),
        'gender_other': ('XPATH', "//label[@for='gender-radio-3']"),

        'user_number': ('ID', 'userNumber'),

        # Компоненты виджета календаря (DatePicker)
        'date_of_birth_input': ('ID', 'dateOfBirthInput'),
        'calendar_month_select': ('CLASS_NAME', 'react-datepicker__month-select'),
        'calendar_year_select': ('CLASS_NAME', 'react-datepicker__year-select'),
        # Динамический локатор для выбора конкретного дня (использует параметризацию через XPATH)
        'calendar_target_day': ('XPATH', "//span[@data-day='{day}']"),

        # Поле автодополнения (кастомный выпадающий список)
        'subjects_input': ('ID', 'subjectsInput'),
        'subjects_auto_complete_option': ('XPATH', "//div[contains(@class, 'subjects-auto-complete__option')]"),

        # Чекбоксы хобби (локаторы на кликабельные label)
        'hobby_sports': ('XPATH', "//label[@for='hobbies-checkbox-1']"),
        'hobby_reading': ('XPATH', "//label[@for='hobbies-checkbox-2']"),
        'hobby_music': ('XPATH', "//label[@for='hobbies-checkbox-3']"),

        # Загрузка файлов и адресный блок
        'upload_picture_btn': ('ID', 'uploadPicture'),
        'current_address': ('ID', 'currentAddress'),

        # Кастомные выпадающие списки (React-Select) штата и города
        'state_dropdown': ('ID', 'state'),
        'city_dropdown': ('ID', 'city'),

        'submit_button': ('ID', 'submit'),

        # Модальное окно подтверждения результатов отправки
        'modal_title': ('ID', 'example-modal-sizes-title-lg'),
        'modal_table_rows': ('XPATH', "//div[@class='modal-body']//tbody/tr"),
        'modal_result': ('ID', 'resultBody'),
    }

    def _close_commercial_banner(self):
        self.banner_button.click_button()

    # --------------------------------------------------------------------------
    # Бизнес-методы (Действия на странице)
    # --------------------------------------------------------------------------
    def fill_personal_info(self, first_name: str, last_name: str, email: str, gender: str, mobile: str):
        """Заполнение основных персональных данных и выбор радиокнопок."""

        self._close_commercial_banner()

        self.first_name.set_text(first_name)
        self.last_name.set_text(last_name)
        self.user_email.set_text(email)

        # Выбор радиокнопки на основе переданного текста
        if gender.lower() == 'male':
            self.gender_male.click_button()
        elif gender.lower() == 'female':
            self.gender_female.click_button()
        else:
            self.gender_other.click_button()

        self.user_number.set_text(mobile)

    def select_date_of_birth(self, year: str, month: str, day: str):
        """Работа со сложным виджетом календаря (React DatePicker)."""
        self.date_of_birth_input.click_button()

        # Выбор из стандартных HTML-селектов внутри виджета
        self.calendar_year_select.select_element_by_value(year)
        self.calendar_month_select.select_element_by_text(month)

        # Динамическая замена плейсхолдера в XPATH для выбора дня
        xpath_tuple = self.locators['calendar_target_day']
        dynamic_xpath = xpath_tuple[1].format(day=day)

        # Поиск и клик по динамически сформированному локатору дня
        day_element = self.driver.find_element(By.XPATH, dynamic_xpath)
        day_element.click()

    def enter_subjects(self, subjects: list):
        """Работа с полем ввода, поддерживающим автодополнение (React-Select)."""
        for subject in subjects:
            self.subjects_input.set_text(subject)
            # Ожидание появления подсказки и нажатие Enter/клик для фиксации элемента
            self.subjects_input.send_keys(Keys.ENTER)

    def select_hobbies(self, hobbies: list):
        """Выбор нескольких чекбоксов."""
        hobbies_map = {
            'sports': self.hobby_sports,
            'reading': self.hobby_reading,
            'music': self.hobby_music
        }
        for hobby in hobbies:
            hobby_lower = hobby.lower()
            if hobby_lower in hobbies_map:
                print(hobbies_map[hobby_lower])
                hobbies_map[hobby_lower].click_button()

    def upload_file(self, file_path: str):
        """Загрузка файла через прямую передачу абсолютного пути в input[type='file']."""
        # По правилам Selenium, для загрузки файлов используется отправка текста (пути к файлу)
        self.upload_picture_btn.send_keys(file_path)

    def fill_address_and_location(self, address: str, state: str, city: str):
        self.current_address.set_text(address)

        self.state_dropdown.click_button()
        self.select_location_option(state)

        self.city_dropdown.click_button()
        self.select_location_option(city)

    def select_location_option(self, name: str):
        locator = (By.XPATH,
            f"//div[@class='state-city-option' and text()='{name}']")
        element = WebDriverWait(self.driver, self.timeout).until(
            ec.visibility_of_element_located(locator))
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
        self.driver.execute_script("arguments[0].click();", element)

    def fill_form(self, first_name: str, last_name: str,
                  email: str, gender: str, mobile: str,
                  year: str, month: str, day: str,
                  subjects: list, hobbies: list,
                  file_path: str, address: str,
                  state: str, city: str):

        self.fill_personal_info(first_name, last_name, email, gender, mobile)
        self.select_date_of_birth(year, month, day)
        self.enter_subjects(subjects)
        self.select_hobbies(hobbies)
        self.upload_file(file_path)
        self.fill_address_and_location(address, state, city)

        return self

    def submit_form(self):
        """Финальная отправка формы кликом по кнопке Submit через JavaScript (защита от перекрытия футером)."""
        self.driver.execute_script("arguments[0].click();", self.submit_button)

    def get_modal_results(self) -> dict:
        labels = [
            "Student Name",
            "Student Email",
            "Gender",
            "Mobile",
            "Date of Birth",
            "Subjects",
            "Hobbies",
            "Picture",
            "Address",
            "State and City"
        ]

        result_data = {}

        for line in self.modal_result.get_text().splitlines():
            for label in labels:
                if line.startswith(label + " "):
                    result_data[label] = line[len(label):].strip()
                    break

        return result_data

    # def get_modal_results(self) -> dict:
    #     """Парсинг результирующей таблицы внутри модального окна в Python-словарь."""
    #     # Ожидаем появление заголовка модального окна для синхронизации
    #     self.modal_title.visibility_of_element_located()
    #
    #     result_data = {}
    #     # Получаем список всех строк tr из таблицы результатов
    #     rows = self.driver.find_elements(By.XPATH, self.locators['modal_table_rows'][1])
    #
    #     for row in rows:
    #         cells = row.find_elements(By.TAG_NAME, "td")
    #         if len(cells) == 2:
    #             label = cells[0].text.strip()
    #             value = cells[1].text.strip()
    #             result_data[label] = value
    #
    #     return result_data
