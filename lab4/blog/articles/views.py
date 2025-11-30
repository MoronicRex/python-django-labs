# articles/views.py
from django.shortcuts import render
from django.http import Http404
from .models import Article


def archive(request):
    """
    Страница со списком всех статей.
    """
    posts = Article.objects.all().order_by('-created_at')
    return render(request, 'archive.html', {"posts": posts})


def get_article(request, article_id):
    """
    Страница одной статьи по её идентификатору.
    """
    try:
        post = Article.objects.get(id=article_id)
    except Article.DoesNotExist:
        raise Http404("Статья не найдена")

    return render(request, 'article.html', {"post": post})
