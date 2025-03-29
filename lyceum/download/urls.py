__all__ = ()

from django.urls import path

from download.views import GetImageView


app_name = "download"

urlpatterns = [
    path("<path:image_path>", GetImageView.as_view(), name="get_image"),
]
