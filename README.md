# AQA Python Project: Saucedemo Login Tests

## Description
Автоматизированные тесты для проверки логина на сайте https://www.saucedemo.com/ с использованием Selenium, Page Object Model и Allure.

## Requirements
- Python 3.10
- Docker (для запуска в контейнере)

## Installation
1. Клонируйте репозиторий: `git clone <repo_url>`
2. Установите зависимости: `pip install -r requirements.txt`

## Running Tests Locally
- Запустите тесты: `pytest tests/test_login.py`
- Сгенерируйте Allure-отчёт: `allure serve allure-results`

## Running in Docker
1. Соберите образ: `docker build -t aqa-saucedemo .`
2. Запустите контейнер: `docker run --rm aqa-saucedemo`
   - Тесты выполнятся внутри контейнера.
3. Для Allure-отчёта: Скопируйте результаты из контейнера и используйте `allure serve`.

## Notes
- Тесты проверяют URL и отображение элементов.
- Для performance_glitch_user используется стандартный таймаут, но он может быть увеличен при необходимости.