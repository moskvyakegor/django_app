from django.urls import path

from about.views import AboutView


__all__ = ()


app_name = "about"
urlpatterns = [
    path(
        "",
        AboutView.as_view(),
        name="index",
    ),
]
