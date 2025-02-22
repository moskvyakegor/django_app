from http import HTTPStatus

from django.http import HttpResponse


def home(request):
    return HttpResponse("<body>Главная</body>")


def coffee(request):
    return HttpResponse(content="Я чайник", status=HTTPStatus.IM_A_TEAPOT)
