from django.urls import path, re_path, register_converter

from .converters import NumberConverter
from .views import item_detail, item_list, re_number

register_converter(NumberConverter, "num")


urlpatterns = [
    path("", item_list),
    path("<int:pk>/", item_detail),
    re_path(r"^re/(?P<number>(0|[1-9][0-9]*))/$", re_number),
    path("converter/<num:number>/", re_number),
]
