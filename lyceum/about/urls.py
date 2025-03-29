__all__ = ()

from django.urls import path

from about.views import AboutView


app_name = "about"
urlpatterns = [
    path("", AboutView.as_view(), name="index"),
]
