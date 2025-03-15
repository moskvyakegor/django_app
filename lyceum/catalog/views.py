from django.db.models import Prefetch
from django.http import HttpResponse, HttpResponseNotFound
from django.shortcuts import get_object_or_404, render

from catalog.models import Item, ItemImage


__all__ = []


def item_list(request):
    items = Item.objects.published()
    return render(
        request,
        "catalog/item_list.html",
        context={"items": list(items)},
    )


def item_detail(request, pk: int):
    queryset = Item.objects.published().prefetch_related(
        Prefetch(
            Item.images.field.related_query_name(),
            queryset=ItemImage.objects.only(
                ItemImage.image.field.name,
                ItemImage.item.field.name,
            ),
        ),
    )

    item = get_object_or_404(queryset, pk=pk)
    if not item.is_published:
        return HttpResponseNotFound("Товар не найден, либо выключен")
    return render(
        request,
        "catalog/item_detail.html",
        context={"item": item},
    )


def re_number(request, number):
    return HttpResponse(f"<body>{int(number)}</body>")
