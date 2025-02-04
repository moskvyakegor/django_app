# Базовое Django приложение

![badge](https://gitlab.crja72.ru/django/2025/spring/course/students/173377-vakzn-course-1340/badges/main/pipeline.svg)

## Инструкция по запуску

1. Склонируйте репозиторий:

    ```bash
    git clone https://gitlab.crja72.ru/django/2025/spring/course/students/173377-vakzn-course-1340
    ```

2. Перейдите в папку, которая появилась после клонирования

3. Создайте виртуальное окружение и активируйте его:

    ```bash
    python3 -m venv .venv
    source .venv/bin/activate
    ```

4. Установите зависимости:

    ```bash
    pip3 install -r requirements/prod.txt
    ```

    Стоит отметить, что данные зависимости являются **минимальными** и с их помощью можно только запустить приложение. Для установки зависимостей для разработки, пожалуйста, пропишите команду ниже:

    ```bash
    pip3 install -r requirements/dev.txt
    ```

    Эта команда установит как и зависимости, необходимые для запуска приложения, так и инструменты для проверки качества кода. Если вам требуются только они, то установите их из `requirements/test.txt`

5. Создайте файл конфигурации `.env` по шаблону `template.env` и заполните его **своими данными**:

    ```bash
    cp template.env .env
    ```

6. Перейдите в папку приложения

    ```bash
    cd lyceum
    ```

7. Наконец, запустите его:

    ```bash
    python3 manage.py runserver
    ```

**Поздравляю, вы запустили (пока что) пустое Django приложение!**
