from django.urls import path

from homepage.views import activate, coffee, echo, echo_submit, home


__all__ = ["app_name", "urlpatterns"]


app_name = "homepage"
urlpatterns = [
    path("activate/<str:username>/", activate, name="activate"),
    path("", home, name="index"),
    path("coffee/", coffee, name="coffee"),
    path("echo/", echo, name="echo"),
    path("echo/submit/", echo_submit, name="submit_echo"),
]
