from django.urls import path, re_path

from .views import item_detail, item_list, re_number


urlpatterns = [
    path("", item_list),
    path("<int:pk>/", item_detail),
    re_path(r"^re/(?P<number>[0-9])/", re_number),
]
