from datetime import datetime

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand
from django.utils import timezone

from my_app.models import Post

User = get_user_model()

# (username, password, is_superuser)
USERS = [
    ("admin", "admin12345", True),
    ("nrouslan", "arjnbv8zge", False),
]

# (title, slug, author, body, (год, месяц, день), статус)
POSTS = [
    (
        "Who was Django Reinhardt?",
        "who-was-django-reinhardt",
        "admin",
        (
            "Jean Reinhardt, known to all by his Romani nickname Django, was a "
            "Belgian-born Romani-French jazz guitarist and composer. He was the "
            "first major jazz talent to emerge from Europe.\n\nHe is regarded as "
            "one of the greatest guitarists of all time."
        ),
        (2024, 1, 1),
        Post.Status.PUBLISHED,
    ),
    (
        "Another post",
        "another-post",
        "admin",
        "Post body.",
        (2024, 1, 15),
        Post.Status.PUBLISHED,
    ),
]


class Command(BaseCommand):
    help = "Предзаполняет БД тестовыми пользователями и постами"

    def add_arguments(self, parser):
        parser.add_argument(
            "--clear",
            action="store_true",
            help="Удалить все существующие посты перед заполнением",
        )
