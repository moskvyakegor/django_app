from django.http import FileResponse
from django.shortcuts import render

from catalog.models import ItemImage, MainImage


__all__ = ("download_image",)


def download_image(request, image_path):
    try:
        image = MainImage.objects.get(image=image_path)
    except MainImage.DoesNotExist:
        try:
            image = ItemImage.objects.get(image=image_path)
        except ItemImage.DoesNotExist:
            return render("homepage:homepage")

    return FileResponse(image.image.open(), as_attachment=True)
