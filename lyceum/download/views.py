from pathlib import Path

from django.conf import settings
from django.http import FileResponse, Http404
from django.utils.translation import gettext_lazy as _
from django.views.generic import View


__all__ = ()


class GetImageView(View):
    def get(self, request, image_path):
        full_path = Path(settings.MEDIA_ROOT) / image_path

        if not full_path.exists():
            raise Http404(_("Image file not found"))

        return FileResponse(open(full_path, "rb"), as_attachment=True)
