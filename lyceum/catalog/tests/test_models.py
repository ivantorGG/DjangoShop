__all__ = ()


import django.core.exceptions
import django.test
import parameterized

import catalog.models


class ModelsTests(django.test.TestCase):
    def setUp(self):
        super().setUp()
        self.category = catalog.models.Category.objects.create(
            name='Test category',
            slug='test-category',
        )
        self.tag = catalog.models.Tag.objects.create(
            name='Test tag',
            slug='test-tag',
        )

    def tearDown(self):
        super().tearDown()
        catalog.models.Category.objects.all().delete()
        catalog.models.Item.objects.all().delete()
        catalog.models.Tag.objects.all().delete()

    @parameterized.parameterized.expand(
        [
            ('Превосходно',),
            ('превосХодно',),
            ('превосходнО',),
            ('не превосходно',),
            ('Роскошно',),
            ('роскошнО',),
            ('не роскошно',),
        ],
    )
    def test_item_validator_positive(self, text):
        items_count = catalog.models.Item.objects.count()

        item = catalog.models.Item(
            name='Test item',
            text=text,
            category=self.category,
        )

        item.full_clean()
        item.save()
        item.tags.add(self.tag)

        self.assertEqual(
            catalog.models.Item.objects.count(),
            items_count + 1,
        )

    @parameterized.parameterized.expand(
        [
            ('',),
            ('1',),  # должно быть больше 1 буквы
            ('Без блестящих слов',),
            ('превосходный',),
            ('превос ходно',),
            ('превос!ходно',),
            ('qweпревосходно',),
            ('йпревосходно',),
            ('роскошный',),
            ('роско шно',),
            ('роск!ошно',),
            ('qweроскошно',),
            ('йроскошно',),
        ],
    )
    def test_item_validator_negative(self, text):
        items_count = catalog.models.Item.objects.count()

        with self.assertRaises(django.core.exceptions.ValidationError):
            item = catalog.models.Item(
                name='Test item',
                text=text,
                category=self.category,
            )

            item.full_clean()
            item.save()

        self.assertEqual(
            catalog.models.Item.objects.count(),
            items_count,
        )

    @parameterized.parameterized.expand(
        [
            (1,),
            (100,),
            (32767,),
        ],
    )
    def test_category_validator_positive(self, weight):
        categories_count = catalog.models.Category.objects.count()

        category = catalog.models.Category(
            name='New test category',
            slug='new-test-category',
            weight=weight,
        )

        category.full_clean()
        category.save()

        self.assertEqual(
            catalog.models.Category.objects.count(),
            categories_count + 1,
        )

    @parameterized.parameterized.expand(
        [
            (-1,),
            (0,),
            (999999999999,),
            ('str',),
        ],
    )
    def test_category_validator_negative(self, weight):
        categories_count = catalog.models.Category.objects.count()

        with self.assertRaises(
            django.core.exceptions.ValidationError,
            msg=weight,
        ):
            categoty = catalog.models.Category(
                name='New test category',
                slug='new-test-category',
                weight=weight,
            )

            categoty.full_clean()
            categoty.save()

        self.assertEqual(
            catalog.models.Category.objects.count(),
            categories_count,
        )
