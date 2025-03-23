from django.urls import path

from download.views import download_image

app_name = "download"

urlpatterns = [
    path("<str:image_path>/", download_image, name="download_image"),
]
