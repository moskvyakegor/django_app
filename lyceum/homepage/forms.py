__all__ = ()

from django.forms import CharField, Form


class EchoForm(Form):
    text = CharField(label="Текст", max_length=1024)
