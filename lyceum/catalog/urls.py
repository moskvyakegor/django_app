from django.urls import path, re_path, register_converter

from catalog.converters import NumberConverter
from catalog.views import (
    friday_items,
    item_detail,
    item_list,
    new_items,
    re_number,
    unverified_items,
)


__all__ = ["app_name", "urlpatterns"]


register_converter(NumberConverter, "num")


app_name = "catalog"
urlpatterns = [
    path("", item_list, name="list-items"),
    path("new/", new_items, name="new-items"),
    path("unverified/", unverified_items, name="unverified-items"),
    path("friday/", friday_items, name="friday-items"),
    path("<int:pk>/", item_detail, name="item-detail"),
    re_path(r"^re/(?P<number>0*[1-9][0-9]*)/$", re_number, name="re-number"),
    path("converter/<num:number>/", re_number, name="converter-number"),
]
