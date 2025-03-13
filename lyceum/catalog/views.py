from django.http import HttpResponse, HttpResponseNotFound
from django.shortcuts import render

from catalog.models import Item


__all__ = []


def item_list(request):
    items = (
        Item.objects.filter(is_published=True)
        .order_by("category__name")
        .select_related("category", "main_image")
    )
    return render(request, "catalog/item_list.html", context={"items": items})


def item_detail(request, pk: int):
    item = (
        Item.objects.filter(pk=pk, is_published=True)
        .select_related("category", "main_image")
        .prefetch_related("tags", "images")
    ).first()
    if not item:
        return HttpResponseNotFound("Товар не найден")
    return render(
        request,
        "catalog/item_detail.html",
        context={
            "item": item,
        },
    )


def re_number(request, number):
    return HttpResponse(f"<body>{int(number)}</body>")
