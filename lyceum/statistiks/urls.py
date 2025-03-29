__all__ = ()

from django.urls import path

from statistiks.views import UserRatedItemListView


app_name = "statistiks"

urlpatterns = [
    path(
        "<int:pk>/",
        UserRatedItemListView.as_view(),
        name="user-rated-item-list",
    ),
]
