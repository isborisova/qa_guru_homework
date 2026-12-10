# Домашка для курса по автоматизации Python живет тут

## Шо делаем

1) Установить виртуальное окружение
- перейти в директорию: в терминале ввести cd и перетащить нужную директорию (так копируется путь)
- открыть терминал и ввести:
```bash
python3 -m venv .venv
```
- активировать виртуальное окружение
```bash
source .venv/bin/activate
```
или вариант для винды:
```bash
.venv\Scripts\Activate.ps1
```

2) Установить зависимости

```bash
python -m pip install -r requirements.txt
```

2) Запустить тестики

| Команда | Назначение |
|---|---|
| `python -m pytest` | Запуск всех тестов |
| `python -m pytest tests/` | Запуск тестов POM |
| `python -m pytest page_factory/` | Запуск тестов Page Factory |
| `python -m pytest tests/test_login_form.py` | Тестирование Login Form |
| `python -m pytest tests/test_text_box.py` | Тестирование Text Box |
| `python -m pytest tests/test_registration_form.py` | Тестирование Student Registration Form |

## Запуск по маркерам

| Команда | Назначение |
|---|---|
| `python -m pytest -m smoke` | Smoke-тесты |
| `python -m pytest -m integration` | Integration-тесты |
| `python -m pytest -m login` | Тесты авторизации |
| `python -m pytest -m text_box` | Тесты Text Box |
| `python -m pytest -m student_registration` | Тесты регистрации |
| `python -m pytest -m "smoke and login"` | Smoke-тесты авторизации |

По умолчанию тестируется в Chrome, можно в Firefox запускать - для этого поменять настройки в conftest