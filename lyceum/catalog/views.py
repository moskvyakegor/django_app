from django.http import HttpResponse, HttpResponseNotFound
from django.shortcuts import get_object_or_404, render

from catalog.models import Item


__all__ = []


def item_list(request):
    items = (
        Item.objects.filter(is_published=True)
        .order_by("category__name")
        .select_related("category", "main_image")
        .prefetch_related("tags", "images")
        .only(
            "id",
            "name",
            "text",
            "tags__name",
            "category__name",
            "main_image__image",
        )
    )
    return render(request, "catalog/item_list.html", context={"items": items})


def item_detail(request, pk: int):
    item = get_object_or_404(Item, pk=pk)
    if not item.is_published:
        return HttpResponseNotFound("Товар не найден, либо он выключен")
    return render(
        request,
        "catalog/item_detail.html",
        context={
            "item": item,
        },
    )


def re_number(request, number):
    return HttpResponse(f"<body>{int(number)}</body>")
