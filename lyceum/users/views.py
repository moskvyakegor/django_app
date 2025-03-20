from datetime import datetime, timedelta, timezone

from django.conf import settings
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from users.forms import EditProfileForm, SignUpForm, ViewProfileForm
from users.models import Profile, User


__all__ = ()


def activate(request, username: str):
    user = get_object_or_404(User, username=username)
    if datetime.now(tz=timezone.utc) - user.date_joined > timedelta(hours=12):
        messages.error(request, "Ссылка на активацию уже протухла :(")
        return render(request, "users/activations/fail.html")

    user.is_active = True
    user.save()
    return render(request, "users/activations/success.html")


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

        return render(
            request,
            "users/signup_success.html",
            {"username": user.username},
        )

    return render(request, "users/signup.html", {"form": form})


def get_user(request, user_id: int):
    profile = get_object_or_404(Profile, user_id=user_id)
    form = ViewProfileForm(
        None,
        instance=profile,
    )
    return render(
        request,
        "users/user.html",
        {"form": form, "profile": profile},
    )


@login_required
def profile(request):
    profile = get_object_or_404(Profile, user=request.user)
    form = EditProfileForm(
        request.POST or None,
        files=request.FILES or None,
        instance=profile,
    )
    if form.is_valid():
        form.save()
        messages.success(request, "Профиль успешно обновлён")
        return redirect("users:profile")

    return render(
        request,
        "users/profile.html",
        {"form": form, "profile": profile},
    )
