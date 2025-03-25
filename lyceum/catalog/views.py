from django.db.models import Prefetch
from django.http import HttpResponse
from django.views.generic import DetailView, ListView, View

from catalog.models import Item, ItemImage


__all__ = (
    "ListItemView",
    "ListNewItems",
    "ListFridayItems",
    "ListUnverifiedItems",
    "ItemDetailView",
    "ReNumberView",
)


class ListItemView(ListView):
    queryset = Item.objects.published()
    model = Item
    context_object_name = "items"
    template_name = "catalog/item_list.html"


class ListNewItems(ListView):
    queryset = Item.objects.new()
    model = Item
    context_object_name = "items"
    template_name = "catalog/item_list.html"


class ListFridayItems(ListView):
    queryset = Item.objects.friday()
    model = Item
    context_object_name = "items"
    template_name = "catalog/item_list.html"


class ListUnverifiedItems(ListView):
    queryset = Item.objects.unverified()
    model = Item
    context_object_name = "items"
    template_name = "catalog/item_list.html"


class ItemDetailView(DetailView):
    template_name = "catalog/item_detail.html"
    queryset = Item.objects.published().prefetch_related(
        Prefetch(
            Item.images.field.related_query_name(),
            queryset=ItemImage.objects.only(
                ItemImage.image.field.name,
                ItemImage.item.field.name,
            ),
        ),
    )
    model = Item
    context_object_name = "item"


class ReNumberView(View):
    def get(self, request, number):
        return HttpResponse(f"<body>{int(number)}</body>")
