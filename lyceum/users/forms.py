from django.contrib.auth.forms import UserChangeForm, UserCreationForm
from django.forms import (
    DateInput,
    Form,
    ModelForm,
)

from users.models import Profile, User


__all__ = ("SignUpForm",)


class BootstrapForm(Form):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.visible_fields():
            field.field.widget.attrs["class"] = "form-control"


class SignUpForm(UserCreationForm, BootstrapForm):
    class Meta(UserCreationForm.Meta):
        model = User
        fields = (User.username.field.name,)


class EditProfileForm(
    ModelForm,
    BootstrapForm,
):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        if self.instance and self.instance.birthday:
            if hasattr(self.instance.birthday, "strftime"):
                self.initial[Profile.birthday.field.name] = (
                    self.instance.birthday.strftime("%Y-%m-%d")
                )

        self.fields[Profile.coffee_count.field.name].disabled = True

    class Meta:
        model = Profile
        fields = (
            Profile.birthday.field.name,
            Profile.image.field.name,
            Profile.coffee_count.field.name,
            Profile.timezone.field.name,
        )

        widgets = {
            Profile.birthday.field.name: DateInput(
                attrs={"type": "date"},
                format="%Y-%m-%d",
            ),
        }


class EditUserForm(
    UserChangeForm,
):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if "password" in self.fields:
            del self.fields["password"]

    class Meta(UserChangeForm.Meta):
        model = User
        fields = (
            User.username.field.name,
            User.email.field.name,
            User.first_name.field.name,
            User.last_name.field.name,
        )
        exclude = (User.password.field.name,)
