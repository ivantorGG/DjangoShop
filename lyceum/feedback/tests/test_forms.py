__all__ = ()


import django.test
import django.urls
import parameterized.parameterized

import feedback.forms


class FormsTests(django.test.TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.form = feedback.forms.FeedbackForm()

    def test_form_context(self):
        response = django.test.Client().get(
            django.urls.reverse('feedback:feedback'),
        )
        self.assertIn('form', response.context)

    @django.test.override_settings(
        ALLOW_REVERSE=False,
    )
    def test_labels(self):
        name_label = self.form.fields['name'].label
        text_label = self.form.fields['text'].label
        mail_label = self.form.fields['mail'].label
        self.assertEqual(
            (name_label, text_label, mail_label),
            ('Имя', 'Сообщение', 'Электронная почта'),
        )

    @django.test.override_settings(
        ALLOW_REVERSE=False,
    )
    def test_help_texts(self):
        mail_help_text = self.form.fields['mail'].help_text
        self.assertEqual(
            mail_help_text,
            'Мы не передадим её третьим котам)',
        )

    def test_form_positive(self):
        form_data = {
            'mail': 'good@mail.com',
            'name': '',
            'text': 'good text',
        }

        response = django.test.Client().post(
            django.urls.reverse('feedback:feedback'),
            data=form_data,
            follow=True,
        )

        self.assertRedirects(
            response,
            django.urls.reverse('feedback:feedback'),
        )

    @parameterized.parameterized.expand(
        [
            ('bad.com',),
            ('bad@mail',),
            ('bad@.com',),
            ('bad@mail.',),
            ('@mail.com',),
        ],
    )
    def test_form_negative(self, mail):
        data = {
            'mail': mail,
            'name': '',
            'text': '',
        }
        form = feedback.forms.FeedbackForm(
            data,
        )

        with self.assertRaisesMessage(
            ValueError,
            'The Feedback could not be created '
            "because the data didn't validate",
        ):
            form.save()

        response = django.test.Client().post(
            django.urls.reverse('feedback:feedback'),
            data,
            follow=True,
        )

        self.assertFormError(
            response.context['form'],
            'mail',
            'Введите правильный адрес электронной почты.',
        )

        self.assertFormError(
            response.context['form'],
            'text',
            'Обязательное поле.',
        )
