from http import HTTPStatus

from django.http import HttpResponse
from django.shortcuts import render
from django.views.decorators.http import require_http_methods

from catalog.models import Item
from homepage.forms import EchoForm


__all__ = []


def home(request):
    items = Item.objects.on_main()
    return render(request, "homepage/main.html", context={"items": items})


def coffee(request):
    return HttpResponse(content="Я чайник", status=HTTPStatus.IM_A_TEAPOT)


@require_http_methods(["GET"])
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
            status=HTTPStatus.MOVED_PERMANENTLY,
        )

    return render(
        request,
        "homepage/submit_echo.html",
        context={"text": form.cleaned_data["text"]},
    )
