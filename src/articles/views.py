"""Django app's views."""

from django.core.paginator import EmptyPage, PageNotAnInteger, Paginator
from django.shortcuts import get_object_or_404, render

from .models import Article, ArticleStatus


def articles_list(request):
    articles_list = Article.published.all()

    # Постраничная разбивка
    paginator = Paginator(articles_list, 3)
    article_number = request.GET.get("page", 1)

    try:
        articles = paginator.page(article_number)
    except PageNotAnInteger:
        articles = paginator.page(1)
    except EmptyPage:
        articles = paginator.page(paginator.num_pages)

    return render(request, "pages/articles-list.html", {"articles": articles})


def article_details(request, year, month, day, slug):
    article = get_object_or_404(
        Article,
        status=ArticleStatus.PUBLISHED,
        published_at__year=year,
        published_at__month=month,
        published_at__day=day,
        slug=slug,
    )
    return render(request, "pages/article-details.html", {"article": article})
