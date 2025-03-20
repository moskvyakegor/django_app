from django.conf import settings
from django.shortcuts import render

from users.forms import SignUpForm
from users.models import User


__all__ = ()


def signup(request):
    form = SignUpForm(request.POST or None)
    if form.is_valid():
        user = User.objects.create_user(
            username=form.cleaned_data["username"],
            password=form.cleaned_data["password_1"],
            is_active=settings.DEFAULT_USER_IS_ACTIVE,
        )

        if not user.is_active:
            ...  # todo add sending activation emails

        return render(request, "users/signup_done.html", {"user": user})

    return render(request, "users/signup.html", {"form": form})
