from http import HTTPStatus

from django.http import HttpResponse
from django.shortcuts import render
from django.views.decorators.http import require_http_methods

from catalog.models import Item
from homepage.forms import EchoForm


__all__ = []


def home(request):
    items = (
        Item.objects.filter(
            is_on_main=True,
            is_published=True,
            category__is_published=True,
        )
        .order_by(
            Item.name.field.name,
        )
        .only(
            "id",
            "name",
            "text",
            "tags__name",
            "category__name",
            "main_image",
        )
        .exclude(tags__is_published=False)
        .select_related("category", "main_image")
        .prefetch_related("tags", "images")
    )
    return render(request, "homepage/main.html", context={"items": items})


def coffee(request):
    return HttpResponse(content="Я чайник", status=HTTPStatus.IM_A_TEAPOT)


def echo(request):
    form = EchoForm()
    return render(request, "homepage/echo.html", context={"form": form})


@require_http_methods(["POST"])
def echo_submit(request):
    form = EchoForm(request.POST)
    if form.is_valid():
        return render(
            request,
            "homepage/submit_echo.html",
            context={"text": form.cleaned_data["text"]},
            status=301,
        )
    return render(
        request,
        "homepage/submit_echo.html",
        context={"text": form.cleaned_data["text"]},
    )
