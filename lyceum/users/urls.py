from django.contrib.auth.views import (
    LoginView,
    LogoutView,
    PasswordChangeDoneView,
    PasswordChangeView,
    PasswordResetCompleteView,
    PasswordResetConfirmView,
    PasswordResetDoneView,
    PasswordResetView,
)
from django.urls import path, reverse_lazy

from users.views import activate, get_user, get_users, profile, signup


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
    path(
        "signup/",
        signup,
        name="signup",
    ),
    path(
        "password_change/",
        PasswordChangeView.as_view(
            template_name="users/passwords/password_change.html",
            success_url=reverse_lazy("users:password_change_done"),
        ),
        name="password_change",
    ),
    path(
        "password_change_done/",
        PasswordChangeDoneView.as_view(
            template_name="users/passwords/password_change_done.html",
        ),
        name="password_change_done",
    ),
    path(
        "password_reset/",
        PasswordResetView.as_view(
            template_name="users/passwords/password_reset.html",
            success_url=reverse_lazy("users:password_reset_done"),
        ),
        name="password_reset",
    ),
    path(
        "password_reset_done/",
        PasswordResetDoneView.as_view(
            template_name="users/passwords/password_reset_done.html",
        ),
        name="password_reset_done",
    ),
    path(
        "password_reset_confirm/<uidb64>/<token>/",
        PasswordResetConfirmView.as_view(
            template_name="users/passwords/password_reset_confirm.html",
            success_url=reverse_lazy("users:password_reset_complete"),
        ),
        name="password_reset_confirm",
    ),
    path(
        "password_reset_complete/",
        PasswordResetCompleteView.as_view(
            template_name="users/passwords/password_reset_complete.html",
        ),
        name="password_reset_complete",
    ),
    path(
        "profile/",
        profile,
        name="profile",
    ),
    path(
        "activate/<str:username>/",
        activate,
        name="activate",
    ),
    path(
        "<int:user_id>/",
        get_user,
        name="user",
    ),
    path(
        "all/",
        get_users,
        name="all_users",
    ),
]
