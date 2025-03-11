from django.urls import path

from about.views import description


__all__ = ["urlpatterns"]


urlpatterns = [
    path("", description, name="about"),
]
