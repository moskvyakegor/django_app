from http import HTTPStatus

from django.http import HttpResponse
from django.shortcuts import render

from catalog.models import Item


__all__ = []


def home(request):
    items = (
        Item.objects.filter(is_on_main=True, is_published=True)
        .order_by(
            Item.name.field.name,
        )
        .only(
            "id",
            "name",
            "text",
            "tags__name",
            "category__name",
            "main_image",
        )
        .select_related("category", "main_image")
        .prefetch_related("tags", "images")
    )
    return render(request, "homepage/main.html", context={"items": items})


def coffee(request):
    return HttpResponse(content="Я чайник", status=HTTPStatus.IM_A_TEAPOT)
