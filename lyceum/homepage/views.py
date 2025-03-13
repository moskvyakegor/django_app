from http import HTTPStatus

from django.http import HttpResponse
from django.shortcuts import render

from catalog.models import Item


__all__ = []


def home(request):
    items = Item.objects.filter(is_on_main=True, is_published=True).order_by(
        Item.name.field.name,
    )
    return render(request, "homepage/main.html", context={"items": items})


def coffee(request):
    return HttpResponse(content="Я чайник", status=HTTPStatus.IM_A_TEAPOT)
