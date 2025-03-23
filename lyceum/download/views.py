from django.http import FileResponse
from django.shortcuts import render

from catalog.models import ItemImage, MainImage


__all__ = ("download_item_image", "download_main_image", "get_image")


def get_image(request, image_path):
    if image_path.startswith("main_images"):
        image = MainImage.objects.get(image=image_path)
    elif image_path.startswith("item_images"):
        image = ItemImage.objects.get(image=image_path)
    else:
        raise ValueError("Invalid image path")

    return FileResponse(image.image.open(), as_attachment=True)
