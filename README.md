### Управление проектом

Установка Django версии 6:

```Shell
pip install Django~=6
```

Создание проекта Django:

```Shell
django-admin startproject <имя проекта> <путь к папке проекта>
```

Запуск проекта:

```Shell
python src/manage.py runserver
```

Создание миграций:

```Shell
python src/manage.py makemigrations
```

Применение миграций:

```Shell
python src/manage.py migrate
```

Создание учётной записи веб-администратора:

```Shell
python src/manage.py createsuperuser
```

Открытие Django Shell:

```Shell
python src/manage.py shell
```

### Разобрать код

```Python
<a href="{% url 'articles:article_details' article.id %}">
    {{ article.title }}
</a>
```
