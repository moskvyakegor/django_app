from django.db.models import Prefetch
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, render

from catalog.models import Category, Item, ItemImage


__all__ = []


def item_list(request):
    return render(
        request,
        "catalog/item_list.html",
        context={"items": []},
    )


def new_items(request):
    return render(
        request,
        "catalog/item_list.html",
        context={"items": []},
    )


def friday_items(request):
    return render(
        request,
        "catalog/item_list.html",
        context={"items": []},
    )


def unverified_items(request):
    return render(
        request,
        "catalog/item_list.html",
        context={"items": []},
    )


def item_detail(request, pk: int):
    return render(
        request,
        "catalog/item_detail.html",
    )


def re_number(request, number):
    return HttpResponse(f"<body>{int(number)}</body>")
