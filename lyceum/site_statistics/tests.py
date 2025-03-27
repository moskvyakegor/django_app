from django.contrib.auth import get_user_model
from django.test import Client, TestCase
from django.urls import reverse

from catalog.models import Category, Item
from rating.models import UserRate
from site_statistics.models import ItemStatistics, UserStatistics


__all__ = ["StatisticsTests"]


User = get_user_model()


class StatisticsTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.user = User.objects.create_user(
            username="test_user",
            password="test123",
        )
        UserStatistics.objects.create(user=cls.user)
        cls.other_user = User.objects.create_user(
            username="other_user",
            password="test123",
        )

        cls.category = Category.objects.create(
            name="Test Category",
            is_published=True,
            slug="test-category",
            weight=100,
        )

        cls.item1 = Item.objects.create(
            name="Test Item 1",
            category=cls.category,
            text="превосходно роскошно item1",
            is_published=True,
        )
        cls.item2 = Item.objects.create(
            name="Test Item 2",
            category=cls.category,
            text="превосходно роскошно item2",
            is_published=True,
        )

        cls.rate1 = UserRate.objects.create(
            user=cls.user,
            item=cls.item1,
            rate=5,
        )
        cls.rate2 = UserRate.objects.create(
            user=cls.user,
            item=cls.item2,
            rate=3,
        )
        cls.rate3 = UserRate.objects.create(
            user=cls.other_user,
            item=cls.item1,
            rate=4,
        )

    def setUp(self):
        self.authorized_client = Client()
        self.authorized_client.force_login(self.user)

    def test_item_statistics_creation(self):
        self.assertTrue(
            ItemStatistics.objects.filter(item=self.item1).exists(),
        )

    def test_user_statistics_properties(self):
        stats = UserStatistics.objects.get(user=self.user)

        self.assertEqual(stats.rates_count, 2)
        self.assertEqual(float(stats.avg_rate), 4.0)
        self.assertEqual(stats.last_best_rate_item, self.item1)
        self.assertEqual(stats.last_worst_rate_item, self.item2)
        self.assertEqual(str(stats), f"Статистика {self.user}")

    def test_item_statistics_properties(self):
        stats = ItemStatistics.objects.get(item=self.item1)

        self.assertEqual(stats.rates_count, 2)
        self.assertEqual(float(stats.avg_rate), 4.5)
        self.assertEqual(stats.last_best_rate_user, self.user)
        self.assertEqual(stats.last_worst_rate_user, self.other_user)
        self.assertEqual(str(stats), f"Статистика {self.item1}")

    def test_user_rated_items_list_view(self):
        response = self.authorized_client.get(
            reverse(
                "site_statistics:user-rated-item-list",
                args=[self.user.id],
            ),
        )

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(
            response,
            "statistics/user_rated_item_list.html",
        )

        items = response.context["items"]
        self.assertEqual(len(items), 2)

        self.assertEqual(items[0], self.item1)
        self.assertEqual(items[1], self.item2)

    def test_unauthorized_access(self):
        client = Client()
        response = client.get(
            reverse(
                "site_statistics:user-rated-item-list",
                args=[self.user.id],
            ),
        )

        self.assertEqual(response.status_code, 302)
        self.assertIn("login", response.url)

    def test_non_existent_user(self):
        response = self.authorized_client.get(
            reverse("site_statistics:user-rated-item-list", args=[9999]),
        )
        self.assertEqual(response.status_code, 404)

    def test_statistics_created_on_item_creation(self):
        new_item = Item.objects.create(
            name="New Test Item",
            category=self.category,
            text="превосходно роскошно new item",
            is_published=True,
        )
        self.assertTrue(ItemStatistics.objects.filter(item=new_item).exists())
