"""Django project's endpoints."""

from django.contrib import admin
from django.urls import include, path
from django.views.generic import RedirectView

urlpatterns = [
    path("", RedirectView.as_view(pattern_name="articles:articles_list", permanent=False)),
    path("admin/", admin.site.urls),
    path("articles/", include("articles.urls", namespace="articles")),
]
