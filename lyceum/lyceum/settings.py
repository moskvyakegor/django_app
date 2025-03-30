from os import getenv
from pathlib import Path

from django.urls import reverse_lazy
from django.utils.translation import gettext_lazy as _
from dotenv import load_dotenv

from lyceum.utils import load_bool_value

BASE_DIR = Path(__file__).resolve().parent.parent


load_dotenv(override=False)

# common settings
SECRET_KEY = getenv("DJANGO_SECRET_KEY", "THIS_IS_NOT_SECRET_KEY")
DEBUG = load_bool_value("DJANGO_DEBUG", False)
ALLOWED_HOSTS = getenv("DJANGO_ALLOWED_HOSTS", "*").split(",")

ALLOW_REVERSE = load_bool_value("DJANGO_ALLOW_REVERSE", True)
DEFAULT_USER_IS_ACTIVE = load_bool_value(
    "DJANGO_DEFAULT_USER_IS_ACTIVE",
    DEBUG,
)

INTERNAL_IPS = [
    "127.0.0.1",
    "::1",
]


# regional settings
LANGUAGE_CODE = "ru-RU"
TIME_ZONE = "UTC"
USE_I18N = True
USE_L10N = True
USE_TZ = True

LOCALE_PATHS = [
    BASE_DIR / "locale",
]

LANGUAGES = [
    ("ru", _("Русский")),
    ("en", _("English")),
]


FIXTURE_DIRS = [
    "fixtures",
]


FIXTURES_DIRS = [
    "lyceum.fixtures",
]

INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    # third party applications
    "django_forms_bootstrap",
    "sorl.thumbnail",
    "tinymce",
    # my applications
    "about.apps.AboutConfig",
    "catalog.apps.CatalogConfig",
    "core.apps.CoreConfig",
    "download.apps.DownloadConfig",
    "feedback.apps.FeedbackConfig",
    "homepage.apps.HomepageConfig",
    "rating.apps.RatingConfig",
    "statistiks.apps.StatistiksConfig",
    "users.apps.UsersConfig",
    # another third-party applications
    "django_cleanup.apps.CleanupConfig",
]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.locale.LocaleMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
    # custom middlewares
    "lyceum.middleware.ReverseMiddleware",
]

ROOT_URLCONF = "lyceum.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": ["templates"],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
                "users.context_processors.birthday_context_processor",
            ],
        },
    },
]

WSGI_APPLICATION = "lyceum.wsgi.application"


DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "db.sqlite3",
    },
}


AUTH_PASSWORD_VALIDATORS = [
    {
        "NAME": (
            "django.contrib.auth.password_validation"
            ".UserAttributeSimilarityValidator"
        ),
    },
    {
        "NAME": (
            "django.contrib.auth.password_validation.MinimumLengthValidator"
        ),
    },
    {
        "NAME": (
            "django.contrib.auth.password_validation.CommonPasswordValidator"
        ),
    },
    {
        "NAME": (
            "django.contrib.auth.password_validation.NumericPasswordValidator"
        ),
    },
]


# other settings
STATIC_URL = "static/"
STATICFILES_DIRS = [
    BASE_DIR / "static_dev",
]

MEDIA_ROOT = "media"
MEDIA_URL = "/media/"


# mail settings
SENDER_MAIL = getenv("DJANGO_MAIL", "goida@timka.space")
EMAIL_BACKEND = "django.core.mail.backends.filebased.EmailBackend"
EMAIL_FILE_PATH = BASE_DIR / "send_mail"

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
SESSION_ENGINE = "django.contrib.sessions.backends.signed_cookies"


# django toolbar setup
if DEBUG:
    INSTALLED_APPS += [
        "debug_toolbar",
    ]
    MIDDLEWARE.insert(0, "debug_toolbar.middleware.DebugToolbarMiddleware")


# auth
LOGIN_URL = reverse_lazy("users:login")
LOGIN_REDIRECT_URL = reverse_lazy("homepage:index")
LOGOUT_REDIRECT_URL = reverse_lazy("homepage:index")
