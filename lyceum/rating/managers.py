from django.db.models import Manager


__all__ = ()


class UserRateManager(Manager):
    def best_user_rate_for_item(self, item):
        from rating.models import UserRate

        return (
            self.filter(item=item)
            .order_by(
                UserRate.rate.field.name,
                UserRate.updated_at.field.name,
            )
            .last()
        )

    def worst_user_rate_for_item(self, item):
        from rating.models import UserRate

        return (
            self.filter(item=item)
            .order_by(
                f"-{UserRate.rate.field.name}",
                UserRate.updated_at.field.name,
            )
            .last()
        )

    def best_user_rate_for_user(self, user):
        from rating.models import UserRate

        return (
            self.filter(user=user)
            .order_by(
                UserRate.rate.field.name,
                UserRate.updated_at.field.name,
            )
            .last()
        )

    def worst_user_rate_for_user(self, user):
        from rating.models import UserRate

        return (
            self.filter(user=user)
            .order_by(
                f"-{UserRate.rate.field.name}",
                UserRate.updated_at.field.name,
            )
            .last()
        )
