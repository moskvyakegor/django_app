from django.forms import Form, IntegerField
from django.utils.translation import gettext_lazy as _


__all__ = ()


class RateForm(Form):
    rate = IntegerField(
        min_value=1,
        max_value=5,
        label=_("Ваша оценка"),
    )
