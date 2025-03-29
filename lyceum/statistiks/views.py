from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import F
from django.shortcuts import get_object_or_404
from django.views.generic import ListView

from catalog.models import Item
from rating.models import UserRate
from users.models import User

__all__ = ("UserRatedItemListView",)


class UserRatedItemListView(LoginRequiredMixin, ListView):
    model = Item
    context_object_name = "items"
    template_name = "statistics/user_rated_item_list.html"

    def get_queryset(self):
        user_id = self.kwargs.get("pk")
        return (
            Item.objects.published()
            .filter(
                rates__user_id=user_id,
            )
            .annotate(
                user_rate=F(f"rates__{UserRate.rate.field.name}"),
            )
            .order_by("-user_rate")
        )

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        user_pk = self.kwargs.get("pk")
        context["target_user"] = get_object_or_404(User, pk=user_pk)
        return context
