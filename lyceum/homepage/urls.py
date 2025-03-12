from django.urls import path

from homepage.views import coffee, home


__all__ = ["homepage", "urlpatterns"]


app_name = "homepage"
urlpatterns = [
    path("", home, name="homepage"),
    path("coffee/", coffee, name="coffee"),
]
