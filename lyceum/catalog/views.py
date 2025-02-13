from django.http import HttpResponse


def item_list(request):
    return HttpResponse("<body>Список элементов</body>")


def item_detail(request, pk: int):
    return HttpResponse("<body>Подробно элемент</body>")


def re_number(request, number):
    return HttpResponse(f"<body>{int(number)}</body>")
