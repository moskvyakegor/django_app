from django.http import HttpResponse, HttpResponseNotFound
from django.shortcuts import get_object_or_404, render

from catalog.models import Item


__all__ = []


def item_list(request):
    items = (
        Item.objects.filter(
            is_published=True,
            category__is_published=True,
        )
        .exclude(tags__is_published=False)
        .order_by("category__name")
        .only("name", "text", "category", "main_image")
        .select_related("category", "main_image")
        .prefetch_related("tags", "images")
    )
    return render(
        request,
        "catalog/item_list.html",
        context={"items": list(items)},
    )


def item_detail(request, pk: int):
    item = get_object_or_404(Item, pk=pk)
    if not item.is_published:
        return HttpResponseNotFound("Товар не найден, либо выключен")
    return render(
        request,
        "catalog/item_detail.html",
        context={"item": item},
    )


def re_number(request, number):
    return HttpResponse(f"<body>{int(number)}</body>")
