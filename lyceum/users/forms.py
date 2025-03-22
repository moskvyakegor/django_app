from django.contrib.auth.forms import UserChangeForm, UserCreationForm
from django.forms import (
    CharField,
    DateInput,
    ImageField,
    HiddenInput,
)

from users.models import Profile, User


__all__ = ("SignUpForm",)


class SignUpForm(UserCreationForm):
    def __init__(self, *args, **kwargs):
        super(SignUpForm, self).__init__(*args, **kwargs)
        for field in self.visible_fields():
            field.field.widget.attrs["class"] = "form-control"

    class Meta:
        model = User
        fields = (User.username.field.name,)

    def save(self):
        super(SignUpForm, self).save()


class EditProfileForm(UserChangeForm):
    birthday = CharField(
        widget=DateInput(attrs={"type": "date"}),
        required=False,
        label="День рождения",
    )
    image = ImageField(required=False, label="Аватарка")
    coffee_count = CharField(disabled=True, label="Выпито кофе")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if "password" in self.fields:
            del self.fields["password"]

        for field in self.visible_fields():
            field.field.widget.attrs["class"] = "form-control"

        if self.instance and hasattr(self.instance, "profile"):
            profile = self.instance.profile
            self.fields["birthday"].initial = profile.birthday.strftime(
                "%Y-%m-%d",
            )
            self.fields["first_name"].initial = profile.user.first_name
            self.fields["last_name"].initial = profile.user.last_name
            self.fields["coffee_count"].initial = profile.coffee_count

    class Meta:
        model = User
        fields = (
            User.username.field.name,
            User.email.field.name,
            User.first_name.field.name,
            User.last_name.field.name,
        )
        exclude = (User.password.field.name,)

    def save(self, commit=True):
        user = super().save(commit=False)

        if commit:
            user.save()

            profile, created = Profile.objects.get_or_create(user=user)
            if self.cleaned_data["birthday"]:
                profile.birthday = self.cleaned_data["birthday"]

            if self.cleaned_data["image"]:
                profile.image = self.cleaned_data["image"]

            profile.save()

        return user
