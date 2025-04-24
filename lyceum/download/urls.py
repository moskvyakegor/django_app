from django.urls import path

from download.views import GetImageView


__all__ = ()


app_name = "download"

urlpatterns = [
    path(
        "<path:image_path>",
        GetImageView.as_view(),
        name="get_image",
    ),
]
