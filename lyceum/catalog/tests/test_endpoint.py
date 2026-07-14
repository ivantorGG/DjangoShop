__all__ = ()


import http

import django.test
import django.urls
import parameterized.parameterized


class StaticURLTests(django.test.TestCase):
    fixtures = ['fixtures/data.json']

    def test_catalog_reverse_endpoint(self):
        url = django.urls.reverse('catalog:item_list')
        response = django.test.Client().get(url)
        self.assertEqual(response.status_code, http.HTTPStatus.OK)

    def test_catalog_pk_reverse_endpoint_positive(self):
        url = django.urls.reverse(
            'catalog:item_detail',
            kwargs={'pk': 1},
        )
        response = django.test.Client().get(url)
        self.assertEqual(response.status_code, http.HTTPStatus.OK)

    @parameterized.parameterized.expand(
        [
            (-2.5,),
            (-1,),
            (2.5,),
            ('',),
            ('string',),
            ('💀',),
        ],
    )
    def test_catalog_pk_reverse_endpoint_negative(self, pk):
        with self.assertRaises(
            (django.urls.exceptions.NoReverseMatch,),
            msg=pk,
        ):
            url = django.urls.reverse(
                'catalog:item_detail',
                kwargs={'pk': pk},
            )
            django.test.Client().get(url)

    def test_catalog_pk_reverse_endpoint_zero(self):
        url = django.urls.reverse(
            'catalog:item_detail',
            kwargs={'pk': 0},
        )
        response = django.test.Client().get(url)
        self.assertEqual(response.status_code, http.HTTPStatus.OK)
