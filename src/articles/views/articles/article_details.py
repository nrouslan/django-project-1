from django.http import HttpRequest, HttpResponse
from django.shortcuts import get_object_or_404, render

from ...models import Article, ArticleStatus


def article_details(
    request: HttpRequest, year: int, month: int, day: int, slug: str
) -> HttpResponse:
    article = get_object_or_404(
        Article,
        status=ArticleStatus.PUBLISHED,
        published_at__year=year,
        published_at__month=month,
        published_at__day=day,
        slug=slug,
    )
    return render(request, "pages/article-details.html", {"article": article})
