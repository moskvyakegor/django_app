from django.urls import path

from homepage.views import coffee, home


__all__ = ["app_name", "urlpatterns"]


app_name = "homepage"
urlpatterns = [
    path("", home, name="index"),
    path("coffee/", coffee, name="coffee"),
]
