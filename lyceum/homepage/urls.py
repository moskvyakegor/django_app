from django.urls import path

from homepage.views import coffee, home


urlpatterns = [
    path("", home, name="homepage"),
    path("coffee/", coffee, name="coffee"),
]
