from django.contrib.auth.views import LoginView, LogoutView
from django.urls import path


__all__ = ("app_name", "urlpatterns")


app_name = "users"
urlpatterns = [
    path(
        "login/",
        LoginView.as_view(template_name="users/login.html"),
        name="login",
    ),
    path(
        "logout/",
        LogoutView.as_view(template_name="users/logout.html"),
        name="logout",
    ),
]
