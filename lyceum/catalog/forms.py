from django.forms import Form, IntegerField


__all__ = ()


class RateForm(Form):
    rate = IntegerField(
        min_value=1,
        max_value=5,
        label="Ваша оценка",
    )
