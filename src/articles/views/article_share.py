from django.core.mail import send_mail
from django.http import HttpRequest, HttpResponse
from django.shortcuts import get_object_or_404, render

from ..models import Article, ArticleStatus
from .forms.article_share_form import ArticleShareForm
from .helpers.get_email_data import get_email_data


def article_share(request: HttpRequest, article_id: int) -> HttpResponse:
    is_email_sent = False

    article = get_object_or_404(Article, id=article_id, status=ArticleStatus.PUBLISHED)
    article_uri = request.build_absolute_uri(article.get_absolute_url())

    if request.method == "GET":
        article_email_form = ArticleShareForm()

    if request.method == "POST":
        article_email_form = ArticleShareForm(request.POST)

        if article_email_form.is_valid():
            email_form_data = article_email_form.cleaned_data
            print(email_form_data)

            send_mail(
                *get_email_data(
                    article.title,
                    article_uri,
                    email_form_data["sender_name"],
                    email_form_data["sender_comments"],
                ),
                email_form_data["sender_email"],
                [email_form_data["recipient_email"]],
                fail_silently=False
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
