from django.http import HttpResponse, HttpResponseNotFound
from django.shortcuts import get_object_or_404, render

from catalog.models import Item, ItemImage


__all__ = []


def item_list(request):
    items = Item.objects.filter(is_published=True).order_by("category__name")
    return render(request, "catalog/item_list.html", context={"items": items})


def item_detail(request, pk: int):
    item = get_object_or_404(Item, pk=pk)
    if not item.is_published:
        return HttpResponseNotFound("Item is not found")
    item_images = ItemImage.objects.filter(item=item).all()
    return render(
        request,
        "catalog/item_detail.html",
        context={
            "item": item,
            "main_img": item.main_image.image.url,
            "imgs": item_images.all(),
            "tags": item.tags.all(),
        },
    )


def re_number(request, number):
    return HttpResponse(f"<body>{int(number)}</body>")
