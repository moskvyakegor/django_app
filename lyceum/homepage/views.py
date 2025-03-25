from datetime import datetime, timedelta, timezone
from http import HTTPStatus

from django.contrib import messages
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, render
from django.views.generic import ListView, View

from catalog.models import Item
from homepage.forms import EchoForm
from users.models import User


__all__ = (
    "HomeView",
    "ActivateView",
    "CoffeeView",
    "EchoView",
    "EchoSubmitView",
)


class HomeView(ListView):
    template_name = "homepage/main.html"
    queryset = Item.objects.on_main()
    context_object_name = "items"
    model = Item


class ActivateView(View):
    def get(self, request, username: str):
        user = get_object_or_404(User, username=username)
        if datetime.now(tz=timezone.utc) - user.date_joined > timedelta(
            hours=12,
        ):
            messages.error(request, "Ссылка на активацию уже протухла :(")
            return render(request, "users/activations/fail.html")

        user.is_active = True
        user.save()

        return render(request, "users/activations/success.html")


class CoffeeView(View):
    def get(self, request):
        if request.user.id:
            request.user.profile.coffee_count += 1
            request.user.profile.save()

        return HttpResponse(content="Я чайник", status=HTTPStatus.IM_A_TEAPOT)


class EchoView(View):
    def get(self, request):
        form = EchoForm()
        return render(request, "homepage/echo.html", context={"form": form})


class EchoSubmitView(View):
    def post(self, request):
        form = EchoForm(request.POST)
        if form.is_valid():
            return HttpResponse(form.cleaned_data["text"])

        return HttpResponse(form.errors["text"])
