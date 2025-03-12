from django.urls import path

from homepage.views import coffee, home


__all__ = ["urlpatterns"]


urlpatterns = [
    path("", home, name="homepage"),
    path("coffee/", coffee, name="coffee"),
]
