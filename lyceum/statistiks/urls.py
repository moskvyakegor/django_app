from django.urls import path

from statistiks.views import UserRatedItemListView


__all__ = ()


app_name = "statistiks"

urlpatterns = [
    path(
        "<int:pk>/",
        UserRatedItemListView.as_view(),
        name="user-rated-item-list",
    ),
]
