__all__ = ()

from django.forms import CharField, Form
from django.utils.translation import gettext_lazy as _


class EchoForm(Form):
    text = CharField(label=_("Текст"), max_length=1024)
