"""Django project's endpoints."""

from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("my_app/", include("my_app.urls", namespace="my_app")),
]
