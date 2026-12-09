"""Django app's endpoints."""

from django.urls import path

from . import views

app_name = "articles"

urlpatterns = [
    path("", views.articles_list, name="articles_list"),
    path(
        "<int:year>/<int:month>/<int:day>/<slug:slug>",
        views.article_details,
        name="article_details",
    ),
    path("<int:article_id>/share", views.article_share, name="article_share"),
]
