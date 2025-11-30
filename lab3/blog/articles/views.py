# articles/views.py
from django.shortcuts import render
from .models import Article


def archive(request):
    """
    Страница со списком всех статей.
    """
    posts = Article.objects.all().order_by('-created_at')
    return render(request, 'archive.html', {"posts": posts})
