from django.shortcuts import render


__all__ = []


def description(request):
    return render(request, "about/about.html")
