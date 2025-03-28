from django.apps import AppConfig


__all__ = ["StatistiksConfig"]


class StatistiksConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "statistiks"
    verbose_name = "Статистика"
