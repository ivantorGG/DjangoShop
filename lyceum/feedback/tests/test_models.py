__all__ = ()


import django.core.exceptions
import django.test
import django.urls
import parameterized.parameterized

import feedback.models


class ModelsTests(django.test.TestCase):
    def test_create_feedback_positive(self):
        feedbacks_count = feedback.models.Feedback.objects.count()
        data = {
            'name': 'Test name',
            'text': 'Test text',
            'mail': 'test@mail.com',
        }

        response = django.test.Client().post(
            django.urls.reverse('feedback:feedback'),
            data=data,
            follow=True,
        )

        self.assertRedirects(
            response,
            django.urls.reverse('feedback:feedback'),
        )
        self.assertEqual(
            feedback.models.Feedback.objects.count(),
            feedbacks_count + 1,
        )
        self.assertTrue(
            feedback.models.Feedback.objects.filter(pk=1).exists(),
        )

    @parameterized.parameterized.expand(
        [
            ('', '', 'good@mail.com'),
            ('', 'good text', ''),
            ('', 'good text', 'bad.com'),
            ('', 'good text', 'bad@mail'),
            ('', 'good text', 'bad@.com'),
            ('', 'good text', 'bad@mail.'),
            ('', 'good text', '@mail.com'),
        ],
    )
    def test_create_feedback_negative(self, name, text, mail):
        feedbacks_count = feedback.models.Feedback.objects.count()

        with self.assertRaises(django.core.exceptions.ValidationError):
            bad_feedback = feedback.models.Feedback(
                name=name,
                text=text,
                mail=mail,
            )

            bad_feedback.full_clean()
            bad_feedback.save()

        self.assertEqual(
            feedback.models.Feedback.objects.count(),
            feedbacks_count,
        )
