from django.http import HttpResponse
from django.shortcuts import render


def index(request) -> HttpResponse:
    context: dict = {
        'title': 'Home',
        'content': 'Главная страница магазина - HOME'
    }

    return render(request, "main/index.html", context)


def about(request) -> HttpResponse:
    return render(request, '')
