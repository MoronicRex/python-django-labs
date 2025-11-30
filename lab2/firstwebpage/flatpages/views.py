from django.shortcuts import render
from django.http import HttpResponse


def home(request):
    return render(request, 'templates/index.html')


def hello(request):
    return HttpResponse("Привет, Мир!")


def static_page(request):
    """
    Страница, которая использует шаблон static_handler.html
    с подключённым CSS.
    """
    return render(request, 'templates/static_handler.html')
