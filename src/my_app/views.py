"""Django app's views."""

from django.http import Http404
from django.shortcuts import render

from .models import Post


def post_list(request):
    posts = Post.objects.all()
    return render(request, "list.html", {"posts": posts})


def post_detail(request, id):
    try:
        post = Post.objects.get(id=id)
    except Post.DoesNotExist:
        raise Http404("No Post found.")
    return render(request, "detail.html", {"post": post})
