from datetime import datetime, timedelta, timezone

from django.conf import settings
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.utils import IntegrityError
from django.shortcuts import get_object_or_404, redirect, render

from users.forms import EditProfileForm, SignUpForm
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
        try:
            user = User.objects.create_user(
                username=form.cleaned_data["username"],
                password=form.cleaned_data["password_1"],
            )
        except IntegrityError:
            messages.error(
                request,
                "Пользователь с таким именем уже существует",
            )
            return render(request, "users/signup.html", {"form": form})

        user.is_active = settings.DEFAULT_USER_IS_ACTIVE
        user.save()

        Profile.objects.create(
            birthday=None,
            image=None,
            coffee_count=0,
            user=user,
        )

        return render(
            request,
            "users/signup_success.html",
            {"username": user.username},
        )

    return render(request, "users/signup.html", {"form": form})


def get_user(request, user_id: int):
    profile = get_object_or_404(Profile, user_id=user_id)
    user = get_object_or_404(User, id=user_id)
    return render(
        request,
        "users/user.html",
        {"profile": profile, "user": user},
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


def get_users(request):
    users = User.objects.filter(is_active=True)
    return render(request, "users/user_list.html", {"users": users})
