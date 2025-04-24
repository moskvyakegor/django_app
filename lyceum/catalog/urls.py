from django.urls import path

from catalog.views import (
    ItemDetailView,
    ListFridayItems,
    ListItemView,
    ListNewItems,
    ListUnverifiedItems,
    RateDeleteView,
)


__all__ = ()


app_name = "catalog"


urlpatterns = [
    path(
        "",
        ListItemView.as_view(),
        name="list-items",
    ),
    path(
        "new/",
        ListNewItems.as_view(),
        name="new-items",
    ),
    path(
        "unverified/",
        ListUnverifiedItems.as_view(),
        name="unverified-items",
    ),
    path(
        "friday/",
        ListFridayItems.as_view(),
        name="friday-items",
    ),
    path(
        "<int:pk>/",
        ItemDetailView.as_view(),
        name="item-detail",
    ),
    path(
        "<int:pk>/delete",
        RateDeleteView.as_view(),
        name="delete-rate",
    ),
]
