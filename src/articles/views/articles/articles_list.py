from django.core.paginator import EmptyPage, PageNotAnInteger, Paginator
from django.http import HttpRequest, HttpResponse
from django.shortcuts import render

from ...models import Article


def articles_list(request: HttpRequest) -> HttpResponse:
    articles_published = Article.published.all()

    paginator = Paginator(articles_published, 3)
    article_number = request.GET.get("page", 1)

    try:
        articles = paginator.page(article_number)
    except PageNotAnInteger:
        articles = paginator.page(1)
    except EmptyPage:
        articles = paginator.page(paginator.num_pages)

    return render(request, "pages/articles-list.html", {"articles": articles})
