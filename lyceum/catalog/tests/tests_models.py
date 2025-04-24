from uuid import uuid4

from django.core.exceptions import ValidationError
from django.test import TestCase
from parameterized import parameterized

from catalog.models import Category, Item


__all__ = ()


class TestCatalogModel(TestCase):
    fixtures = ["data.json"]

    @parameterized.expand(
        [
            ("123",),
            ("пктмгшуктеуроскошноhcnrcyt",),
            ("превосходноуермтукнтмегткмнтеогтнлмтке",),
            ("р@скошно",),
            ("rtvumervuter8tl",),
            ("роскошнопревосходно",),
            ("роскошный;;;гсцьшлуцс",),
            ("превосходн",),
            ("превосходнo",),
            ("hcturetnlvlyn",),
            ("превосходнооооо",),
            ("роскооошно",),
            ("роскошный",),
            (" ",),
            ("ро с кошный",),
            (""),
            ("тесттесттест",),
            ("превосходный",),
            ("превосходный,роскошный",),
            ("роскошное",),
            ("роскош`но",),
            ("qwerty_превосходно",),
            ("роскошно_qwerty",),
        ],
    )
    def test_invalid_text(self, text):
        with self.assertRaises(ValidationError):
            item = Item.objects.get(pk=2)
            item.text = text
            item.full_clean()
            item.save()

    @parameterized.expand(
        [
            ("превосходно!",),
            ("^^^^роскошно!",),
            ("роскошно превосходно",),
            ("!!роскошно :)прекрасно",),
            ("роскошно!",),
            ("!превосходно!",),
            ("превосходно",),
            ("роскошно превосходно",),
            ("роскошно пупупупуп",),
            ("превосходно, роскошно!",),
            ("роскошно`",),
            ("очень прекрасно и роскошно",),
        ],
    )
    def test_correct_text(self, text):
        item = Item.objects.get(pk=2)
        item.text = text
        item.full_clean()
        item.save()

    @parameterized.expand(
        [
            (-1111,),
            (0,),
            (100000000,),
        ],
    )
    def test_invalid_category_weight(self, value):
        with self.assertRaises(ValidationError):
            category = Category.objects.get(pk=2)
            category.weight = int(value)
            category.full_clean()
            category.save()

    @parameterized.expand(
        [
            ("тесрьм!!",),
            ("тест-...",),
            ("gnrcyerk!@#$",),
        ],
    )
    def test_invalid_category_slug(self, text):
        with self.assertRaises(ValidationError):
            category = Category.objects.get(pk=2)
            category.slug = text
            category.full_clean()
            category.save()

    @parameterized.expand(
        [
            ("test",),
            ("tes-tsrsrf",),
            ("test1-test3",),
        ],
    )
    def test_invalid_tag_slug(self, text):
        category = Category.objects.get(pk=2)
        category.slug = text
        category.full_clean()
        category.save()

    @parameterized.expand(
        [
            "cocиски",
            "соcИски",
            "СоСиСкИ",
            "сосиски!",
            "сосисkи",
            "со сис ки",
        ],
    )
    def test_duplicated_name(self, name):
        orig_category = Category.objects.get(pk=1)
        orig_category.name = "сосиски"
        orig_category.save()

        with self.assertRaises(ValidationError):
            Category.objects.create(
                name=name,
                is_published=True,
                slug=str(uuid4()),
                weight=100,
            )

    @parameterized.expand(["Boва", "Вова", "Вoвa", "вова"])
    def test_duplicated_name_second(self, name):
        orig_category = Category.objects.get(pk=2)
        orig_category.name = "Вова"
        orig_category.save()

        with self.assertRaises(ValidationError):
            Category.objects.create(
                name=name,
                is_published=True,
                slug=str(uuid4()),
                weight=100,
            )
