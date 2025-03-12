from http import HTTPStatus

from django.http import HttpResponse
from django.shortcuts import render


__all__ = []


def home(request):
    return render(request, "homepage/main.html")


def coffee(request):
    return HttpResponse(content="Я чайник", status=HTTPStatus.IM_A_TEAPOT)
