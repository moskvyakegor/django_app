from django.http import HttpResponse


def home(request):
    return HttpResponse("<body>Главная</body>")


def coffee(request):
    return HttpResponse(
        content="<body>Я чайник</body>",
        status_code=418
    )
