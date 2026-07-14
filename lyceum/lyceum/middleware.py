__all__ = ()


import re

from django.conf import settings

RUSSIAN_WORDS_REGEX = re.compile(r'\b[а-яА-ЯёЁ]+\b')


class ReverseRussianWordsMiddleware:
    counter = 0

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):

        response = self.get_response(request)

        if not settings.ALLOW_REVERSE:
            return response

        ReverseRussianWordsMiddleware.counter += 1
        ReverseRussianWordsMiddleware.counter %= 10

        if not ReverseRussianWordsMiddleware.counter and hasattr(
            response,
            'content',
        ):
            response.content = re.sub(
                RUSSIAN_WORDS_REGEX,
                lambda ru_word_match: ru_word_match.group()[::-1],
                response.content.decode(),
            ).encode(response.charset)

        return response
