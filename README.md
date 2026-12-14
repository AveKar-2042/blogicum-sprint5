# Блогикум. Часть 2. Публикации

Учебный проект Яндекс Практикума на Django 5.1.1 и SQLite. Главная страница выводит пять последних доступных публикаций. Для скрытых категорий, неопубликованных и будущих записей сайт возвращает 404.

## Локальный запуск

В активированном виртуальном окружении Python 3.12 выполните из корня проекта

```sh
python -m pip install -r requirements.txt
python blogicum/manage.py migrate
python blogicum/manage.py loaddata db.json
python blogicum/manage.py runserver
```

Откройте http://127.0.0.1:8000/. Для входа в /admin/ создайте администратора командой `python blogicum/manage.py createsuperuser`. Для сохранения сессий между перезапусками задайте переменную окружения `DJANGO_SECRET_KEY`.

Запуск тестов — `python -m pytest`.
