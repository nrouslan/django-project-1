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

### Архив

Использование классов представлений:

```Python
from django.views.generic import ListView

class ArticlesListView(ListView):
    """Альтернативное представление списка постов"""

    queryset = Article.published.all()
    context_object_name = "articles"

    template_name = "pages/articles-list.html"
    paginate_by = 3

urlpatterns = [
    path("", views.ArticlesListView.as_view(), name="articles_list"),
]

% include "components/pagination.html" with page=page_obj%
```

### Отправка сообщения на почту

```Python
import os

from django.core.mail import send_mail
from dotenv import load_dotenv

load_dotenv()

print(os.environ["GMAIL_HOST_USER"])
print(os.environ["GMAIL_HOST_PASSWORD"])

send_mail(
    subject="Тестовое письмо",
    message="Привет! Это сообщение отправлено из Django.",
    from_email=os.environ["GMAIL_HOST_USER"],
    recipient_list=[os.environ["GMAIL_HOST_USER"]],
    fail_silently=False,
)
```
