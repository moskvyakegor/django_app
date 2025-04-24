from django.forms import CharField, Form
from django.utils.translation import gettext_lazy as _


__all__ = ()


class EchoForm(Form):
    text = CharField(label=_("Текст"), max_length=1024)
