from django.forms import CharField, Form


__all__ = ["EchoForm"]


class EchoForm(Form):
    text = CharField(label="Текст", max_length=1024)
