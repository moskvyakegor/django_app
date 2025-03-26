from django.urls import path, re_path, register_converter

from catalog.converters import NumberConverter
from catalog.views import (
    ItemDetailView,
    ListFridayItems,
    ListItemView,
    ListNewItems,
    ListUnverifiedItems,
    RateDeleteView,
    ReNumberView,
)


__all__ = ["app_name", "urlpatterns"]


register_converter(NumberConverter, "num")


app_name = "catalog"
urlpatterns = [
    path("", ListItemView.as_view(), name="list-items"),
    path("new/", ListNewItems.as_view(), name="new-items"),
    path(
        "unverified/",
        ListUnverifiedItems.as_view(),
        name="unverified-items",
    ),
    path("friday/", ListFridayItems.as_view(), name="friday-items"),
    path("<int:pk>/", ItemDetailView.as_view(), name="item-detail"),
    path("<int:pk>/delete", RateDeleteView.as_view(), name="delete-rate"),
    re_path(
        r"^re/(?P<number>0*[1-9][0-9]*)/$",
        ReNumberView.as_view(),
        name="re-number",
    ),
    path(
        "converter/<num:number>/",
        ReNumberView.as_view(),
        name="converter-number",
    ),
]
