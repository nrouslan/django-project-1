# from django.core.mail import send_mail
# from django.core.paginator import EmptyPage, PageNotAnInteger, Paginator
# from django.views.generic import ListView


from django.http import HttpRequest, HttpResponse
from django.shortcuts import get_object_or_404, render
from django.views.decorators.http import require_POST

from ...forms import CommentForm
from ...models import Article, ArticleStatus, Comment


@require_POST
def create_comment(request: HttpRequest, article_id: int) -> HttpResponse:
    comment_form = CommentForm(data=request.POST)
    article = get_object_or_404(Article, id=article_id, status=ArticleStatus.PUBLISHED)

    comment: Comment | None = None
    if comment_form.is_valid():
        comment = comment_form.save(commit=False)
        comment.article = article  # type: ignore
        comment.save()  # type: ignore

    return render(
        request,
        "ariticles/article/comment.html",
        {"article": article, "comment_form": comment_form, "comment": comment},
    )
