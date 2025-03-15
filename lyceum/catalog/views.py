from django.db.models import Prefetch
from django.http import HttpResponse, HttpResponseNotFound
from django.shortcuts import get_object_or_404, render

from catalog.models import Category, Item, ItemImage, Tag


__all__ = []


def item_list(request):
    items = Item.objects.published()
    return render(
        request,
        "catalog/item_list.html",
        context={"items": list(items)},
    )


def item_detail(request, pk: int):
    queryset = (
        Item.objects.published()
        .only(
            Item.name.field.name,
            Item.text.field.name,
            Item.main_image.field.name,
            Item.category.field.name,
            f"{Item.category.field.name}__{Category.name.field.name}",
            f"{Item.tags.field.name}__{Tag.name.field.name}",
            f"{Item.images.field.related_query_name()}__"
            f"{ItemImage.image.field.name}",
        )
        .prefetch_related(
            Prefetch(
                Item.images.field.related_query_name(),
                queryset=ItemImage.objects.only(
                    ItemImage.image.field.name,
                    ItemImage.item.field.name,
                ),
            ),
        )
        .defer(Item.is_published.field.name)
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
