"""Django app's endpoints."""

from django.urls import path

from .views import article_details, article_share, articles_list

app_name = "articles"

urlpatterns = [
    path("", articles_list, name="articles_list"),
    path(
        "<int:year>/<int:month>/<int:day>/<slug:slug>",
        article_details,
        name="article_details",
    ),
    path("<int:article_id>/share", article_share, name="article_share"),
]
