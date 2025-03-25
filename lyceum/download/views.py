from pathlib import Path

from django.conf import settings
from django.http import FileResponse, Http404
from django.shortcuts import get_object_or_404
from django.views.generic import View

from catalog.models import ItemImage, MainImage


__all__ = ("GetImageView",)


class GetImageView(View):
    def get(self, request, image_path):
        if image_path.startswith("main_images"):
            get_object_or_404(MainImage, image=image_path)
        elif image_path.startswith("item_images"):
            get_object_or_404(ItemImage, image=image_path)

        full_path = Path(settings.MEDIA_ROOT) / image_path

        if not full_path.exists():
            raise Http404("Image file not found")

        return FileResponse(open(full_path, "rb"), as_attachment=True)
