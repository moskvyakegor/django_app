from django.urls import path

from homepage.views import (
    ActivateView,
    CoffeeView,
    EchoSubmitView,
    EchoView,
    HomeView,
)


__all__ = ()


app_name = "homepage"

urlpatterns = [
    path(
        "activate/<str:username>/",
        ActivateView.as_view(),
        name="activate",
    ),
    path(
        "",
        HomeView.as_view(),
        name="index",
    ),
    path(
        "coffee/",
        CoffeeView.as_view(),
        name="coffee",
    ),
    path(
        "echo/",
        EchoView.as_view(),
        name="echo",
    ),
    path(
        "echo/submit/",
        EchoSubmitView.as_view(),
        name="submit_echo",
    ),
]
