from datetime import datetime, timedelta, timezone
from http import HTTPStatus

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, render
from django.views.decorators.http import require_http_methods

from catalog.models import Item
from homepage.forms import EchoForm
from users.models import Profile, User


__all__ = []


def home(request):
    items = Item.objects.on_main()
    return render(request, "homepage/main.html", context={"items": items})


def activate(request, username: str):
    user = get_object_or_404(User, username=username)
    if datetime.now(tz=timezone.utc) - user.date_joined > timedelta(
        hours=12,
    ):
        messages.error(request, "Ссылка на активацию уже протухла :(")
        return render(request, "users/activations/fail.html")

    user.is_active = True
    user.save()

    Profile.objects.create(
        birthday=None,
        image=None,
        coffee_count=0,
        user=user,
    )
    return render(request, "users/activations/success.html")


@login_required
def coffee(request):
    profile = get_object_or_404(Profile, user=request.user)
    profile.coffee_count += 1
    profile.save()

    return HttpResponse(content="Я чайник", status=HTTPStatus.IM_A_TEAPOT)


@require_http_methods(["GET"])
def echo(request):
    form = EchoForm()
    return render(request, "homepage/echo.html", context={"form": form})


@require_http_methods(["POST"])
def echo_submit(request):
    form = EchoForm(request.POST)
    if form.is_valid():
        return HttpResponse(form.cleaned_data["text"])

    return HttpResponse(form.errors["text"])
