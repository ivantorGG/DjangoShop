__all__ = ()


import re
import time

import django.core.exceptions
import django.db.models
import sorl.thumbnail
import transliterate
import transliterate.exceptions

import core.managers

ONLY_LETTERS_REGEX = re.compile(r'[\W_]+')
SIMILAR_SYMBOLS = {
    # RU -> EN | lowercase
    'а': 'a',
    'ь': 'b',
    'с': 'c',
    'е': 'e',
    'ё': 'e',
    'э': 'e',
    'т': 't',
    'г': 'r',
    'у': 'y',
    'р': 'p',
    'к': 'k',
    'х': 'x',
    'п': 'n',
    'м': 'm',
    # RU -> EN | uppercase
    'У': 'Y',
    'К': 'K',
    'Ё': 'E',
    'Е': 'E',
    'Н': 'H',
    'Х': 'X',
    'Ь': 'b',
    'А': 'A',
    'Р': 'P',
    'С': 'C',
    'М': 'M',
    'Т': 'T',
    # RU|EN -> DIGITS
    'б': '6',
    'B': '8',
    'В': '8',
    'l': '1',
    'I': '1',
    'z': '2',
    'з': '3',
    'З': '3',
    'Z': '2',
    'S': '5',
    's': '5',
    'О': '0',
    'O': '0',
    'o': '0',
    'о': '0',
}


def item_images_path(instance, filename):
    pk = instance.item_id or 'tmp'  # In case uploaded without item existment
    return f'catalog/{pk}_{time.time()}_{filename}'


class PublishedWithNameBaseModel(django.db.models.Model):
    objects = core.managers.PublishedManager()

    is_published = django.db.models.BooleanField('опубликовано', default=True)
    name = django.db.models.CharField(
        'название',
        max_length=150,
        help_text='максимум - 150 символов',
        unique=True,
    )

    class Meta:
        ordering = ('name', '-id')
        abstract = True

    def __str__(self):
        return self.name[:15]


class PublishedCanonicalNameBaseModel(PublishedWithNameBaseModel):
    canonical_name = django.db.models.CharField(
        'каноническое название',
        null=True,
        unique=True,
        editable=False,
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

    def _generate_canonical_name(self):
        name = self._replace_similar_symbols(self.name)
        name = name.lower()
        name = ONLY_LETTERS_REGEX.sub('', name)
        try:
            name = transliterate.translit(
                name,
                reversed=True,
            )
        except transliterate.exceptions.LanguageDetectionError:
            pass

        return name

    def _replace_similar_symbols(self, name):
        return ''.join([SIMILAR_SYMBOLS.get(let, let) for let in name])

    class Meta:
        abstract = True

    def save(self, *args, **kwargs):
        self.canonical_name = self._generate_canonical_name()
        super().save(*args, **kwargs)

    def clean(self, *args, **kwargs):
        self.canonical_name = self._generate_canonical_name()
        super().clean(*args, **kwargs)
        if (
            type(self)
            .objects.filter(canonical_name=self.canonical_name)
            .exclude(id=self.id)
            .count()
            > 0
        ):
            raise django.core.exceptions.ValidationError(
                f'Найден {self._meta.verbose_name} с похожим именем.',
            )


class ImageBaseModel(django.db.models.Model):
    image = django.db.models.ImageField(
        'картинка',
        upload_to=item_images_path,
        blank=True,
        null=True,
        default=None,
    )

    class Meta:
        abstract = True

    def get_image_50x50(self):
        if self.image:
            return sorl.thumbnail.get_thumbnail(
                self.image,
                '50x50',
                crop='center',
                quality=51,
            )

        return None

    def get_image_300x300(self):
        if self.image:
            return sorl.thumbnail.get_thumbnail(
                self.image,
                '300x300',
                crop='center',
                quality=51,
            )

        return None
