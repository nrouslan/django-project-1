"""Django app's views."""

from django.core.mail import send_mail
from django.core.paginator import EmptyPage, PageNotAnInteger, Paginator
from django.http import HttpRequest, HttpResponse
from django.shortcuts import get_object_or_404, render

from .forms import ArticleEmailForm
from .helpers import get_email_info
from .models import Article, ArticleStatus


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


def article_share(request: HttpRequest, article_id: int) -> HttpResponse:
    is_email_sent = False

    article = get_object_or_404(Article, id=article_id, status=ArticleStatus.PUBLISHED)
    article_uri = request.build_absolute_uri(article.get_absolute_url())

    if request.method == "GET":
        article_email_form = ArticleEmailForm()

    if request.method == "POST":
        article_email_form = ArticleEmailForm(request.POST)

        if article_email_form.is_valid():
            email_form_data = article_email_form.cleaned_data
            print(email_form_data)

            send_mail(
                "email_subject",
                "email_message",
                email_form_data["sender_email"],
                [email_form_data["recipient_email"]],
            )
            is_email_sent = True

            sender_name = email_form_data["sender_name"]
            sender_comments = email_form_data["sender_comments"]

            email_subject, email_message = (
                *get_email_info(
                    article.title, article_uri, sender_name, sender_comments
                ),
            )

            send_mail(
                email_subject,
                email_message,
                email_form_data["sender_email"],
                [email_form_data["recipient_email"]],
            )

            is_email_sent = True

    return render(
        request,
        "pages/article-share.html",
        {
            "article": article,
            "article_email_form": article_email_form,
            "is_email_sent": is_email_sent,
        },
    )
