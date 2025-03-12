from django.urls import path

from about.views import description


__all__ = ["app_name", "urlpatterns"]


app_name = "about"
urlpatterns = [
    path("", description, name="index"),
]
