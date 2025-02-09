from django.urls import path

from .views import item_detail, item_list


urlpatterns = [
    path("", item_list),
    path("<int:pk>/", item_detail),
]
