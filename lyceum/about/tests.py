__all__ = ()


import http

import django.test


class StaticURLTests(django.test.TestCase):
    def test_about_reverse_endpoint(self):
        url = django.urls.reverse('about:about')
        response = django.test.Client().get(url)
        self.assertEqual(response.status_code, http.HTTPStatus.OK)
