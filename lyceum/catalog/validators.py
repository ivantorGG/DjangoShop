__all__ = ()


import re

import django.core.validators
import django.utils.deconstruct


@django.utils.deconstruct.deconstructible
class ValidateMustContain:
    def __init__(self, *words):
        self.words = {word.lower() for word in words}
        self.words_regex = re.compile(fr'\b({"|".join(self.words)})\b')

    def __call__(self, value):
        if not re.search(self.words_regex, value.lower()):
            raise django.core.validators.ValidationError(
                'Обязательно используйте одно из следующих слов: '
                f'{", ".join(self.words)}',
            )

    def __eq__(self, other):
        return isinstance(other, self.__class__) and self.words == other.words
