from http import HTTPStatus

from django.http import HttpResponse
from django.utils.decorators import decorator_from_middleware

from lyceum.middleware import ReverseMiddleware


def home(request):
    return HttpResponse("Главная")


@decorator_from_middleware(ReverseMiddleware)
def coffee(request):
    return HttpResponse(content="Я чайник", status=HTTPStatus.IM_A_TEAPOT)
