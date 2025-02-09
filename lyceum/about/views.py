from django.http import HttpResponse


def description(request):
    return HttpResponse("<body>О проекте</body>")


def coffee(requrest):
    return HttpResponse(
        content="<body>Я чайник</body>",
        status_code=418
    )
