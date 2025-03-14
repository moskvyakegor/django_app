from django.forms import Form, CharField


class EchoForm(Form):
    text = CharField(label="Текст", max_length=100)
