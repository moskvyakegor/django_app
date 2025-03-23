from django.urls import path

from download.views import get_image

app_name = "download"

urlpatterns = [
    path("<path:image_path>", get_image, name="get_image"),
]
