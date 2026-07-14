__all__ = ()

import http

import django.test
import django.urls


class StaticUrlsTests(django.test.TestCase):
    def test_feedback_reverse_endpoint(self):
        url = django.urls.reverse('feedback:feedback')
        response = django.test.Client().get(url)
        self.assertEqual(response.status_code, http.HTTPStatus.OK)
