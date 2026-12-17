from django.conf import settings
from django.db import models
from django.urls import reverse


class ArticleStatus(models.TextChoices):
    DRAFT = "DF", "Draft"
    PUBLISHED = "PB", "Published"


class PublishedArticlesManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(status=ArticleStatus.PUBLISHED)


class Article(models.Model):
    objects = models.Manager()
    published = PublishedArticlesManager()

    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="articles_articles",
    )

    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique_for_date="published_at")
    body = models.TextField()
    status = models.CharField(
        max_length=10,
        choices=ArticleStatus.choices,
        default=ArticleStatus.DRAFT,
    )

    created_at = models.DateTimeField(auto_now_add=True)
    published_at = models.DateTimeField(null=True, blank=True)
    updated_at = models.DateTimeField(auto_now=True)

    def get_absolute_url(self):
        return reverse(
            "articles:article_details",
            args=[
                self.published_at.year,
                self.published_at.month,
                self.published_at.day,
                self.slug,
            ],
        )

    class Meta:
        ordering = ["-published_at"]
        indexes = [models.Index(fields=["status", "-published_at"])]

    def __str__(self) -> str:
        return self.title


class Comment(models.Model):
    article = models.ForeignKey(
        Article, on_delete=models.CASCADE, related_name="articles_comments"
    )

    name = models.CharField(max_length=50)
    email = models.EmailField()
    body = models.TextField()

    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        indexes = [models.Index(fields=["-created_at"])]

    def __str__(self) -> str:
        return f"Комментарий от {self.name} по статье '{self.article}'"
