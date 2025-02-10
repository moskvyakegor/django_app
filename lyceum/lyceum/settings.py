from os import getenv
from pathlib import Path

from dotenv import load_dotenv

# load system env variables
system_secret_key = getenv("DJANGO_SECRET_KEY")
system_debug = getenv("DJANGO_DEBUG", "true").lower() in (
    "true",
    "1",
    "yes",
    "y",
)
system_allowed_hosts = getenv("DJANGO_ALLOWED_HOSTS", "*").split(",")
system_allow_reverse = getenv("DJANGO_ALLOW_REVERSE", "true").lower() in (
    "true",
    "",
    "True",
    "yes",
    "YES",
    "1",
    "y",
)

BASE_DIR = Path(__file__).resolve().parent.parent


load_dotenv()

# common settings
SECRET_KEY = (
    getenv("DJANGO_SECRET_KEY", "THIS_IS_NOT_SECRET_KEY")
    if not system_secret_key
    else system_secret_key
)

DEBUG = (
    getenv("DJANGO_DEBUG", "true").lower() in ("true", "1", "yes", "y")
    if not system_debug
    else system_debug
)

ALLOWED_HOSTS = (
    getenv("DJANGO_ALLOWED_HOSTS", "*").split(",")
    if not system_allowed_hosts
    else system_allowed_hosts
)

ALLOW_REVERSE = (
    getenv("DJANGO_ALLOW_REVERSE", "true").lower()
    in (
        "true",
        "",
        "True",
        "yes",
        "YES",
        "1",
        "y",
    )
    if not system_allow_reverse
    else system_allow_reverse
)

INTERNAL_IPS = [
    "127.0.0.1",
    "::1",
]


# regional settings
LANGUAGE_CODE = "en-us"
TIME_ZONE = "UTC"
USE_I18N = True
USE_TZ = True


INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    # my applications
    "about.apps.AboutConfig",
    "catalog.apps.CatalogConfig",
    "homepage.apps.HomepageConfig",
]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
    "lyceum.middlewares.ReverseMiddlware",
]

ROOT_URLCONF = "lyceum.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

WSGI_APPLICATION = "lyceum.wsgi.application"


DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "db.sqlite3",
    }
}


AUTH_PASSWORD_VALIDATORS = [
    {
        "NAME": (  # noqa
            "django.contrib.auth"  # noqa
            ".password_validation.UserAttributeSimilarityValidator"  # noqa
        ),  # noqa
    },
    {
        "NAME": (  # noqa
            "django.contrib.auth"  # noqa
            ".password_validation.MinimumLengthValidator"  # noqa
        ),  # noqa
    },
    {
        "NAME": (  # noqa
            "django.contrib.auth"  # noqa
            ".password_validation.CommonPasswordValidator"  # noqa
        ),  # noqa
    },
    {
        "NAME": (  # noqa
            "django.contrib.auth"  # noqa
            ".password_validation.NumericPasswordValidator"  # noqa
        ),  # noqa
    },
]


# other settings
STATIC_URL = "static/"
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"


# django toolbar setup
if DEBUG:
    try:
        import debug_toolbar

        debug_toolbar.APP_NAME
        INSTALLED_APPS += [
            "debug_toolbar",
        ]
        MIDDLEWARE += [
            "debug_toolbar.middleware.DebugToolbarMiddleware",
        ]
    except ModuleNotFoundError:
        ...
