from django.apps import AppConfig


__all__ = ["SiteStatisticsConfig"]


class SiteStatisticsConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "site_statistics"
    verbose_name = "Статистика"
