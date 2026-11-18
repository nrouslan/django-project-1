from django.conf import settings
from django.db import models
from django.utils import timezone


# class PublishedManager(models.Manager):
#     def get_queryset(self):
#         return super().get_queryset().filter(status=Post.Status.PUBLISHED)


class Post(models.Model):
    class Status(models.TextChoices):
        DRAFT = "DF", "Draft"
        PUBLISHED = "PB", "Published"

    # defaultManager = models.Manager()
    # publishedManager = PublishedManager()

    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="blog_posts",
    )

    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=250, unique_for_date="published_at")
    body = models.TextField()
    status = models.CharField(
        max_length=2, choices=Status.choices, default=Status.DRAFT
    )

    created_at = models.DateTimeField(auto_now_add=True)
    published_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        indexes = [models.Index(fields=["-published_at"])]
        ordering = ["-published_at"]

    def __str__(self):
        return self.title
