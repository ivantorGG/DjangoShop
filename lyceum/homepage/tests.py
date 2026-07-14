__all__ = ()


import http

import django.test
import django.urls

import core.tests


class StaticURLTests(django.test.TestCase):
    def test_homepage_reverse_endpoint(self):
        url = django.urls.reverse('homepage:home')
        response = django.test.Client().get(url)
        self.assertEqual(response.status_code, http.HTTPStatus.OK)

    @django.test.override_settings(
        ALLOW_REVERSE=False,
    )
    def test_coffee_reverse_content(self):
        url = django.urls.reverse('homepage:coffee')
        response = django.test.Client().get(url)
        self.assertEqual(response.status_code, http.HTTPStatus.IM_A_TEAPOT)
        self.assertIn('Я чайник'.encode(), response.content)

    def test_echo_reverse_endpoint_positive(self):
        url = django.urls.reverse('homepage:echo')
        response = django.test.Client().get(url)
        self.assertEqual(response.status_code, http.HTTPStatus.OK)

    def test_echo_reverse_endpoint_negative(self):
        url = django.urls.reverse('homepage:echo')
        response = django.test.Client().post(url, data={})
        self.assertEqual(
            response.status_code,
            http.HTTPStatus.METHOD_NOT_ALLOWED,
        )

    def test_echo_submit_reverse_endpoint_positive(self):
        url = django.urls.reverse('homepage:echo_submit')
        response = django.test.Client().post(url, data={'text': 'test text'})
        self.assertEqual(
            response.status_code,
            http.HTTPStatus.OK,
        )

    def test_echo_submit_reverse_endpoint_negative(self):
        url = django.urls.reverse('homepage:echo_submit')
        response = django.test.Client().get(url)
        self.assertEqual(
            response.status_code,
            http.HTTPStatus.METHOD_NOT_ALLOWED,
        )


class ContexTests(core.tests.CheckFieldsTestCase):
    fixtures = ['fixtures/data.json']

    def test_item_context(self):
        response = django.test.Client().get(
            django.urls.reverse('homepage:home'),
        )
        self.assertIn('items', response.context)
        self.assertEqual(len(response.context['items']), 4)

    def test_items_fields(self):
        response = django.test.Client().get(
            django.urls.reverse('homepage:home'),
        )
        item = response.context['items'].first()
        exists = ('name', 'text', 'category_id')
        prefetched = ('tags',)
        not_loaded = ('main_image', 'is_on_main', 'is_published')

        self.check_context_value(
            item,
            exists,
            prefetched,
            not_loaded,
        )
        self.check_context_value(
            item.tags.all().first(),
            ('name',),
            (),
            ('is_published'),
        )
