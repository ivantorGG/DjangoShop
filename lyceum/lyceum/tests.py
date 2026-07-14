__all__ = ()


import collections

import django.test
import django.utils


class ReverseRussianWordsTests(django.test.TestCase):
    def test_reverse_russian_words_default(self):
        django.utils.translation.activate('ru')
        # default value of ALLOW_REVERSE is True, it's enabled
        contents = collections.Counter(
            self.client.get('/coffee/').content for _ in range(10)
        )
        self.assertIn(
            'Я чайник',
            contents.most_common(1)[0][0].decode(),
        )
        self.assertIn(
            'Я кинйач',
            contents.most_common(2)[1][0].decode(),
        )

        self.assertEqual(9, contents.most_common(1)[0][1])
        self.assertEqual(1, contents.most_common(2)[1][1])

    @django.test.override_settings(
        ALLOW_REVERSE=False,
    )
    def test_reverse_russian_words_disabled(self):
        contents = {self.client.get('/coffee/').content for _ in range(10)}
        self.assertEqual(1, len(contents))
        self.assertIn('Я чайник', list(contents)[0].decode())
