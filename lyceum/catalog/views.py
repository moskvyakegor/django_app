from django.contrib import messages
from django.db.models import Prefetch
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render

from catalog.forms import RateForm
from catalog.models import Item, ItemImage
from rating.models import UserRate


__all__ = []


def item_list(request):
    items = Item.objects.published()

    return render(
        request,
        "catalog/item_list.html",
        context={"items": items},
    )


def new_items(request):
    items = Item.objects.new()
    return render(
        request,
        "catalog/item_list.html",
        context={"items": items},
    )


def friday_items(request):
    items = Item.objects.friday()
    return render(
        request,
        "catalog/item_list.html",
        context={"items": items},
    )


def unverified_items(request):
    items = Item.objects.unverified()
    return render(
        request,
        "catalog/item_list.html",
        context={"items": items},
    )


def item_detail(request, pk: int):
    form = RateForm(request.POST or None)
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

    if not request.user.is_authenticated:
        return render(
            request,
            "catalog/item_detail.html",
            context={"item": item},
        )

    user_rate = UserRate.objects.filter(user=request.user, item=item).first()
    if user_rate:
        form.fields["rate"].initial = user_rate.rate

    if form.is_valid():
        rate = form.cleaned_data["rate"]
        try:
            user_rate = UserRate(
                user=request.user,
                item=item,
                rate=rate,
            )
            user_rate.full_clean()
            user_rate.save()
        except Exception:
            user_rate = UserRate.objects.get(user=request.user, item=item)
            user_rate.rate = rate
            user_rate.save()

        messages.success(request, "Ваш отзыв успешно сохранен!")
        return redirect("catalog:item-detail", pk=pk)

    return render(
        request,
        "catalog/item_detail.html",
        context={"item": item, "form": form},
    )


def re_number(request, number):
    return HttpResponse(f"<body>{int(number)}</body>")
