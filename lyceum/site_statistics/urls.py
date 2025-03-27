from django.urls import path

from site_statistics.views import UserRatedItemListView


app_name = "site_statistics"

urlpatterns = [
    path(
        "<int:pk>/",
        UserRatedItemListView.as_view(),
        name="user-rated-item-list",
    ),
]
