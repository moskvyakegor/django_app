from django.conf import settings
from django.conf.urls.i18n import i18n_patterns
from django.conf.urls.static import static
from django.contrib import admin
import django.contrib.auth.urls
from django.urls import include, path


__all__ = ()


urlpatterns = [
    path(
        "",
        include("homepage.urls"),
    ),
    path(
        "about/",
        include("about.urls"),
    ),
    path(
        "catalog/",
        include("catalog.urls"),
    ),
    path(
        "download/",
        include("download.urls"),
    ),
    path(
        "feedback/",
        include("feedback.urls"),
    ),
    path(
        "statistics/",
        include("statistiks.urls"),
    ),
    path(
        "users/",
        include("users.urls"),
    ),
    # django urls
    path(
        "users/",
        include(django.contrib.auth.urls),
    ),
    path(
        "admin/",
        admin.site.urls,
    ),
    path(
        "i18n/",
        include(django.conf.urls.i18n),
    ),
    # third party apps
    path(
        "tinymce/",
        include("tinymce.urls"),
    ),
]

if settings.DEBUG:
    from debug_toolbar.toolbar import debug_toolbar_urls

    urlpatterns += debug_toolbar_urls()
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT,
    )

urlpatterns += i18n_patterns(
    prefix_default_language="ru-RU",
)
