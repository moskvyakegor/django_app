from django.conf import settings
from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.utils import IntegrityError
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse_lazy
from django.utils.functional import cached_property
from django.views.generic import CreateView, DetailView, ListView, TemplateView

from catalog.models import Item
from statistiks.models import UserStatistics
from users.forms import EditProfileForm, EditUserForm, SignUpForm
from users.models import Profile, User


__all__ = ("ProfileView", "SignupView", "UserDetailView", "UserListView")


class SignupView(CreateView):
    form_class = SignUpForm
    template_name = "users/signup.html"
    success_url = reverse_lazy("homepage:homepage")

    def form_valid(self, form):
        try:
            user = User.objects.create_user(
                username=form.cleaned_data["username"],
                password=form.cleaned_data["password1"],
            )
            Profile.objects.create(
                birthday=None,
                image=None,
                coffee_count=0,
                user=user,
            )
        except IntegrityError:
            messages.error(
                self.request,
                "Пользователь с таким именем уже существует",
            )
            return render(self.request, "users/signup.html", {"form": form})

        user.is_active = settings.DEFAULT_USER_IS_ACTIVE
        user.save()

        return render(
            self.request,
            "users/signup_success.html",
            {"username": user.username},
        )


class UserDetailView(DetailView):
    model = User
    template_name = "users/user.html"
    pk_url_kwarg = "user_id"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["profile"] = get_object_or_404(Profile, user=self.object)
        return context


class ProfileView(LoginRequiredMixin, TemplateView):
    template_name = "users/profile.html"

    def get_profile(self):
        return Profile.objects.get_or_create(user=self.request.user)[0]

    @cached_property
    def get_statistics(self):
        return UserStatistics.objects.get_or_create(user=self.request.user)[0]

    def get_items(self):
        items_queryset = Item.published()
        return items_queryset.first(), items_queryset.last()

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        profile = self.get_profile()

        context["form"] = kwargs.get(
            "form",
            EditUserForm(instance=self.request.user),
        )
        context["profile_form"] = kwargs.get(
            "profile_form",
            EditProfileForm(instance=profile),
        )
        context["profile"] = profile
        context["statistics"] = self.get_statistics

        return context

    def post(self, request, *args, **kwargs):
        profile = self.get_profile()
        user_form = EditUserForm(
            request.POST,
            files=request.FILES,
            instance=request.user,
        )
        profile_form = EditProfileForm(
            request.POST,
            files=request.FILES,
            instance=profile,
        )

        if user_form.is_valid():
            user_form.save()
            messages.success(request, "Профиль успешно обновлён")
            if profile_form.is_valid():
                profile_form.save()
                return redirect("users:profile")

            return redirect("users:profile")

        return self.render_to_response(
            self.get_context_data(
                form=user_form,
                profile_form=profile_form,
            ),
        )


class UserListView(ListView):
    model = User
    template_name = "users/user_list.html"
    context_object_name = "users"

    def get_queryset(self):
        return User.objects.filter(is_active=True)
