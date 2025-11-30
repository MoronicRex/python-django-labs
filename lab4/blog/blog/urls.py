# blog/urls.py
from django.contrib import admin
from django.urls import path, re_path

from articles.views import archive, get_article

urlpatterns = [
    path('admin/', admin.site.urls),

    # Главная страница – список всех статей
    path('', archive, name='archive'),

    # Страница одной статьи по её id
    re_path(r'^article/(?P<article_id>\d+)/$', get_article, name='get_article'),
]
