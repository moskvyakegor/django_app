from django.forms import (
    CharField,
    DateInput,
    Form,
    ModelForm,
    PasswordInput,
    ValidationError,
)

from users.models import Profile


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


class ViewProfileForm(ModelForm):
    username = CharField(max_length=150, label="Имя пользователя")
    first_name = CharField(max_length=150, label="Имя", initial="не указано")
    last_name = CharField(
        max_length=150,
        label="Фамилия",
        initial="не указано",
    )
    email = CharField(max_length=254, label="Email")

    class Meta:
        model = Profile
        exclude = (
            Profile.id.field.name,
            Profile.user.field.name,
            Profile.image.field.name,
        )

        widgets = {
            Profile.birthday.field.name: DateInput(
                attrs={"type": "date"},
                format="%Y-%m-%d",  # Добавляем явный формат
            ),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["birthday"].initial = self.instance.birthday
        if (
            self.instance
            and hasattr(self.instance, "user")
            and self.instance.user
        ):
            self.fields["username"].initial = self.instance.user.username
            self.fields["email"].initial = self.instance.user.email

        for field in self.visible_fields():
            field.field.disabled = True


class EditProfileForm(ModelForm):
    username = CharField(max_length=150, label="Имя пользователя")
    email = CharField(max_length=254, label="Email")

    class Meta:
        model = Profile
        exclude = (
            Profile.id.field.name,
            Profile.user.field.name,
            Profile.coffee_count.field.name,
        )

        widgets = {
            Profile.birthday.field.name: DateInput(
                attrs={"type": "date"},
                format="%Y-%m-%d",  # Добавляем явный формат
            ),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["birthday"].initial = self.instance.birthday
        if (
            self.instance
            and hasattr(self.instance, "user")
            and self.instance.user
        ):
            self.fields["username"].initial = self.instance.user.username
            self.fields["email"].initial = self.instance.user.email

    def save(self, commit=True):
        profile = super().save(commit=False)

        if hasattr(profile, "user") and profile.user:
            profile.user.username = self.cleaned_data["username"]
            profile.user.email = self.cleaned_data["email"]
            if commit:
                profile.user.save()

        if commit:
            profile.save()

        return profile
