# Базовое Django приложение

*я конечно не знаю что будет дальше*

![](https://gitlab.crja72.ru/django/2025/spring/course/students/173377-vakzn-course-1340/badges/main/pipeline.svg)

## Инструкция по запуску:
1. Склонируйте репозиторий:
```bash
git clone https://gitlab.crja72.ru/django/2025/spring/course/students/173377-vakzn-course-1340
```
2. Перейдите в папку, которая появилась после клонирования
3. Создайте виртуальное окружение и активируйте его: 
```bash
python3 -m venv .venv
source venv/bin/activate
```
4. Установите зависимости:
```bash
pip3 install -r requirements/prod.txt
```
5. Внесите конфеденциальные данные в `.env` в корневой папке (ниже указан пример наполнения данного файла):
```
SECRET_KEY=ОченьБезопаснаяПоследовательностьКоторуюНиктоНеВзломает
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
