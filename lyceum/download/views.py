import os

from django.conf import settings
from django.http import FileResponse, Http404
from django.shortcuts import get_object_or_404

from catalog.models import ItemImage, MainImage


__all__ = ("get_image",)


def get_image(request, image_path):
    if image_path.startswith("main_images"):
        get_object_or_404(MainImage, image=image_path)
    elif image_path.startswith("item_images"):
        get_object_or_404(ItemImage, image=image_path)

    full_path = os.path.join(settings.MEDIA_ROOT, image_path)
    if not os.path.exists(full_path):
        raise Http404("Image file not found")

    return FileResponse(open(full_path, "rb"), as_attachment=True)
