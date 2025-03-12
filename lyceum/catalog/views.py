from django.http import HttpResponse
from django.shortcuts import render


__all__ = []


def item_list(request):
    return render(request, "catalog/item_list.html")


def item_detail(request, pk: int):
    return render(
        request,
        "catalog/item_detail.html",
        context={"title": "test"},
    )


def re_number(request, number):
    return HttpResponse(f"<body>{int(number)}</body>")
