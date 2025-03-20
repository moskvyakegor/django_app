from django.forms import CharField, Form, PasswordInput, ValidationError


__all__ = ("SignUpForm",)


class SignUpForm(Form):
    def __init__(self, *args, **kwargs):
        super(SignUpForm, self).__init__(*args, **kwargs)
        for field in self.visible_fields():
            field.field.widget.attrs["class"] = "form-control"

    username = CharField(max_length=150, label="Имя пользователя")
    password_1 = CharField(widget=PasswordInput, label="Пароль")
    password_2 = CharField(
        widget=PasswordInput,
        label="Повторите пароль",
    )

    def clean(self):
        cleaned_data = super().clean()

        password_1 = cleaned_data.get("password_1")
        password_2 = cleaned_data.get("password_2")

        if password_1 != password_2:
            raise ValidationError("Пароли не совпадают")

        return cleaned_data
