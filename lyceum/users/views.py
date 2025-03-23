from django.conf import settings
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.utils import IntegrityError
from django.shortcuts import get_object_or_404, redirect, render

from users.forms import EditProfileForm, EditUserForm, SignUpForm
from users.models import Profile, User


__all__ = ()


def signup(request):
    form = SignUpForm(request.POST or None)
    if form.is_valid():
        try:
            user = User.objects.create_user(
                username=form.cleaned_data["username"],
                password=form.cleaned_data["password1"],
            )
            Profile.objects.create(
                birthday=None,
                image=None,
                coffee_count=0,
                user=user,
            )
        except IntegrityError:
            messages.error(
                request,
                "Пользователь с таким именем уже существует",
            )
            return render(request, "users/signup.html", {"form": form})

        user.is_active = settings.DEFAULT_USER_IS_ACTIVE
        user.save()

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
    profile = Profile.objects.filter(user=request.user).first()
    if not profile:
        profile = Profile.objects.create(
            birthday=None,
            image=None,
            coffee_count=0,
            user=request.user,
        )

    user_form = EditUserForm(
        request.POST or None,
        files=request.FILES or None,
        instance=request.user,
    )
    profile_form = EditProfileForm(
        request.POST or None,
        files=request.FILES or None,
        instance=profile,
    )
    if user_form.is_valid():
        user_form.save()
        messages.success(request, "Профиль успешно обновлён")
        if profile_form.is_valid():
            profile_form.save()
            return redirect("users:profile")

        return redirect("users:profile")

    return render(
        request,
        "users/profile.html",
        {"form": user_form, "profile_form": profile_form, "profile": profile},
    )


def get_users(request):
    users = User.objects.filter(is_active=True)
    return render(request, "users/user_list.html", {"users": users})
