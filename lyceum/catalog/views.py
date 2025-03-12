from django.http import HttpResponse
from django.shortcuts import render

from catalog.models import Item


__all__ = []


def item_list(request):
    items = Item.objects.filter(is_published=True).order_by("category__name")
    return render(request, "catalog/item_list.html", context={"items": items})


def item_detail(request, pk: int):
    return render(
        request,
        "catalog/item_detail.html",
        context={"title": "test"},
    )


def re_number(request, number):
    return HttpResponse(f"<body>{int(number)}</body>")
