__all__ = ()


import http
import unittest.mock

import django.contrib.auth
import django.test
import django.urls
import django.utils.timezone
import parameterized.parameterized

import users.forms


class FormsTests(django.test.TestCase):
    def test_form_context(self):
        response = django.test.Client().get(
            django.urls.reverse('users:signup'),
        )
        self.assertIn('form', response.context)

    def test_form_positive(self):
        count_users = django.contrib.auth.get_user_model().objects.count()

        form_data = {
            'username': 'good@mail.com',
            'password1': '111111Jd',
            'password2': '111111Jd',
        }

        response = django.test.Client().post(
            django.urls.reverse('users:signup'),
            data=form_data,
            follow=True,
        )

        self.assertRedirects(
            response,
            django.urls.reverse('users:login'),
        )

        self.assertEqual(
            django.contrib.auth.get_user_model().objects.count(),
            count_users + 1,
        )

    def test_form_negative(self):
        data = {
            'usrename': '',
            'password1': '',
            'password2': '',
        }
        form = users.forms.UserCreationForm(
            data,
        )

        with self.assertRaisesMessage(
            ValueError,
            "The User could not be created because the data didn't validate.",
        ):
            form.save()

        response = django.test.Client().post(
            django.urls.reverse('users:signup'),
            data,
            follow=True,
        )

        self.assertFormError(
            response.context['form'],
            'password1',
            'Обязательное поле.',
        )

        self.assertFormError(
            response.context['form'],
            'password2',
            'Обязательное поле.',
        )


class ActivateTests(django.test.TestCase):
    @django.test.override_settings(
        ALLOW_REVERSE=False,
    )
    def test_reverse_endpoint_positive(self):
        form_data = {
            'username': 'good@mail.com',
            'password1': '111111Jd',
            'password2': '111111Jd',
        }

        django.test.Client().post(
            django.urls.reverse('users:signup'),
            data=form_data,
        )

        url = django.urls.reverse('users:activate', args=('good@mail.com',))
        response = django.test.Client().get(url)
        self.assertEqual(response.status_code, http.HTTPStatus.OK)
        self.assertIn('Вы успешно активированы.', response.content.decode())

    @parameterized.parameterized.expand(
        [
            (-2.5,),
            (-1,),
            (2.5,),
        ],
    )
    def test_reverse_endpoint_negative(self, username):
        url = django.urls.reverse('users:activate', args=(username,))
        response = django.test.Client().get(url)
        self.assertEqual(response.status_code, http.HTTPStatus.NOT_FOUND)

    @django.test.override_settings(
        ALLOW_REVERSE=False,
        DEFAULT_USER_IS_ACTIVE=False,
    )
    def test_reverse_endpoint_expired(self):
        form_data = {
            'username': 'good@mail.com',
            'password1': '111111Jd',
            'password2': '111111Jd',
        }

        django.test.Client().post(
            django.urls.reverse('users:signup'),
            data=form_data,
        )

        user = django.contrib.auth.get_user_model().objects.get(
            username='good@mail.com',
        )
        self.assertFalse(user.is_active)
        url = django.urls.reverse('users:activate', args=('good@mail.com',))

        with unittest.mock.patch(
            'django.utils.timezone.now',
            return_value=django.utils.timezone.now()
            + django.utils.timezone.timedelta(hours=13),
        ):
            response = django.test.Client().get(url)

        self.assertEqual(response.status_code, http.HTTPStatus.OK)
        self.assertIn('Срок активации истёк.', response.content.decode())

    @django.test.override_settings(
        ALLOW_REVERSE=False,
        DEFAULT_USER_IS_ACTIVE=True,
    )
    def test_default_user_active(self):
        form_data = {
            'username': 'good@mail.com',
            'password1': '111111Jd',
            'password2': '111111Jd',
        }

        django.test.Client().post(
            django.urls.reverse('users:signup'),
            data=form_data,
        )

        user = django.contrib.auth.get_user_model().objects.get(
            username='good@mail.com',
        )
        self.assertTrue(user.is_active)
