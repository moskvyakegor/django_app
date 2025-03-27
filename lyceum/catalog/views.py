from django.contrib import messages
from django.db.models import Prefetch
from django.http import HttpResponse
from django.shortcuts import redirect
from django.urls import reverse
from django.views.generic import DeleteView, DetailView, ListView, View
from django.views.generic.edit import FormMixin

from catalog.forms import RateForm
from catalog.models import Item, ItemImage
from rating.models import UserRate


__all__ = (
    "ListItemView",
    "ListNewItems",
    "ListFridayItems",
    "ListUnverifiedItems",
    "ItemDetailView",
    "ReNumberView",
)


class ListItemView(ListView):
    queryset = Item.objects.published()
    model = Item
    context_object_name = "items"
    template_name = "catalog/item_list.html"


class ListNewItems(ListView):
    queryset = Item.objects.new()
    model = Item
    context_object_name = "items"
    template_name = "catalog/item_list.html"


class ListFridayItems(ListView):
    queryset = Item.objects.friday()
    model = Item
    context_object_name = "items"
    template_name = "catalog/item_list.html"


class ListUnverifiedItems(ListView):
    queryset = Item.objects.unverified()
    model = Item
    context_object_name = "items"
    template_name = "catalog/item_list.html"


class ItemDetailView(DetailView, FormMixin):
    template_name = "catalog/item_detail.html"
    queryset = Item.objects.published().prefetch_related(
        Prefetch(
            Item.images.field.related_query_name(),
            queryset=ItemImage.objects.only(
                ItemImage.image.field.name,
                ItemImage.item.field.name,
            ),
        ),
    )
    model = Item
    form_class = RateForm
    context_object_name = "item"

    def post(self, request, *args, **kwargs):
        self.object = self.get_object()
        form = self.get_form()
        if form.is_valid():
            return self.form_valid(form)

        return self.form_invalid(form)

    def form_valid(self, form):
        rate = UserRate.objects.filter(
            user=self.request.user,
            item=self.object,
        ).first()
        if rate:
            rate.rate = form.cleaned_data["rate"]
        else:
            rate = UserRate(
                user=self.request.user,
                item=self.object,
                rate=form.cleaned_data["rate"],
            )

        rate.save()
        messages.success(self.request, "Ваша оценка сохранена")
        return super().form_valid(form)

    def get_form(self, form_class=None):
        if self.request.user.is_authenticated:
            form = super().get_form(form_class)
            rate = UserRate.objects.filter(
                user=self.request.user,
                item=self.object,
            ).first()
            if rate and form:
                form.fields[UserRate.rate.field.name].initial = rate.rate

            return form

        return None

    def get_success_url(self):
        return reverse("catalog:item-detail", args=[self.get_object().pk])

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        item = context["item"]
        user = self.request.user
        user_rate = (
            item.statistics.user_rate(user.id)
            if user.is_authenticated
            else None
        )
        context["user_rate"] = user_rate
        return context


class RateDeleteView(DeleteView):
    model = UserRate

    def get_object(self, queryset=None):
        return UserRate.objects.filter(
            user=self.request.user,
            item=self.kwargs["pk"],
        ).first()

    def post(self, request, *args, **kwargs):
        item = self.get_object()
        if not item:
            messages.error(self.request, "Вы не оценивали этот товар")
            return redirect("catalog:item-detail", pk=self.kwargs["pk"])

        messages.success(self.request, "Ваша оценка удалена")
        return super().post(request, *args, **kwargs)

    def get_success_url(self):
        return reverse("catalog:item-detail", args=[self.object.item.pk])


class ReNumberView(View):
    def get(self, request, number):
        return HttpResponse(f"<body>{int(number)}</body>")
